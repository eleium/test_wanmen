#!/usr/bin/env python3
"""
GitHub 公开资源加速下载器（合法版）
用途：仅用于下载 GitHub 上公开可访问的仓库、Release、Raw 文件等。
请遵守 GitHub 服务条款及所在国家/地区的法律法规。
不提供、不鼓励任何翻墙或绕过访问限制的行为。
"""

import json
import os
import queue
import sys
import threading
import time
from urllib.parse import urlparse

try:
    import requests
    from tqdm import tqdm
except ImportError:
    print("缺少依赖,请先运行:pip3 install requests tqdm")
    sys.exit(1)

CONFIG_FILE = "gh_downloader_config.json"
TASKS_FILE = "gh_downloader_tasks.json"


class DownloadTask:
    def __init__(self, url, save_path, mirror="", proxy="", threads=3, retry=3):
        self.url = url
        self.save_path = save_path
        self.mirror = mirror  # 镜像前缀，例如 https://hub.gitmirror.com/
        self.proxy = proxy  # 代理，例如 http://127.0.0.1:7890
        self.threads = threads
        self.retry = retry
        self.status = "pending"  # pending / downloading / completed / failed
        self.progress = 0
        self.total = 0
        self.error = ""


class GitHubDownloader:
    def __init__(self, config_path=CONFIG_FILE):
        self.config_path = config_path
        self.config = self._load_config()
        self.tasks = []
        self.task_queue = queue.Queue()
        self.lock = threading.Lock()
        self.stop_event = threading.Event()

    def _load_config(self):
        default = {
            "mirror": "",  # 留空则直连 github.com
            "proxy": "",  # 留空则不使用代理
            "threads": 3,  # 全局默认并发任务数
            "download_dir": "./github_downloads",
            "retry": 3,
            "timeout": 30,
        }
        if os.path.exists(config_path):
            try:
                with open(config_path, "r", encoding="utf-8") as f:
                    user_cfg = json.load(f)
                default.update(user_cfg)
            except Exception as e:
                print(f"[!] 加载配置失败，使用默认值: {e}")
        return default

    def save_config(self):
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
        print(f"[i] 配置已保存到 {self.config_path}")

    def add_task(self, url, save_name=None, mirror=None, proxy=None, threads=None):
        mirror = mirror if mirror is not None else self.config["mirror"]
        proxy = proxy if proxy is not None else self.config["proxy"]
        threads = threads if threads is not None else self.config["threads"]

        if save_name is None:
            save_name = urlparse(url).path.strip("/").split("/")[-1] or "download"

        save_path = os.path.join(self.config["download_dir"], save_name)
        task = DownloadTask(
            url, save_path, mirror, proxy, threads, self.config["retry"]
        )
        self.tasks.append(task)
        self.task_queue.put(task)
        self._save_tasks()
        print(f"[+] 添加任务: {url}")
        print(f"    保存至: {save_path}")
        return task

    def _save_tasks(self):
        data = []
        for t in self.tasks:
            data.append(
                {
                    "url": t.url,
                    "save_path": t.save_path,
                    "mirror": t.mirror,
                    "proxy": t.proxy,
                    "threads": t.threads,
                    "status": t.status,
                    "progress": t.progress,
                    "total": t.total,
                    "error": t.error,
                }
            )
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def _load_tasks(self):
        if not os.path.exists(TASKS_FILE):
            return
        try:
            with open(TASKS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            for item in data:
                t = DownloadTask(
                    item["url"],
                    item["save_path"],
                    item.get("mirror", ""),
                    item.get("proxy", ""),
                    item.get("threads", 3),
                    item.get("retry", 3),
                )
                t.status = item.get("status", "pending")
                t.progress = item.get("progress", 0)
                t.total = item.get("total", 0)
                t.error = item.get("error", "")
                self.tasks.append(t)
                if t.status == "pending":
                    self.task_queue.put(t)
        except Exception as e:
            print(f"[!] 加载历史任务失败: {e}")

    def _resolve_url(self, task):
        """若配置了镜像前缀，把 github.com 替换为镜像域名"""
        if task.mirror and "github.com" in task.url:
            path = (
                task.url.split("github.com/", 1)[-1]
                if "github.com/" in task.url
                else ""
            )
            return task.mirror.rstrip("/") + "/" + path
        return task.url

    def _download_chunk(self, task, start, end, part_path, session, pbar, lock):
        """下载单个字节区间（分块）"""
        headers = {"Range": f"bytes={start}-{end}"}
        attempt = 0
        while attempt < task.retry and not self.stop_event.is_set():
            try:
                resp = session.get(
                    task._actual_url,
                    headers=headers,
                    stream=True,
                    timeout=self.config["timeout"],
                )
                # 如果服务器不支持 Range 返回 200，抛出异常让上层回退单线程
                if resp.status_code == 200:
                    raise Exception("SERVER_NO_RANGE")
                resp.raise_for_status()

                mode = "r+b" if os.path.exists(part_path) else "wb"
                with open(part_path, mode) as f:
                    f.seek(start)
                    for chunk in resp.iter_content(chunk_size=8192):
                        if self.stop_event.is_set():
                            return
                        if chunk:
                            f.write(chunk)
                            with lock:
                                pbar.update(len(chunk))
                return
            except Exception as e:
                attempt += 1
                if "SERVER_NO_RANGE" in str(e):
                    raise
                time.sleep(1)
        raise Exception(f"分块下载失败，重试 {task.retry} 次后仍失败")

    def _download_file(self, task):
        task.status = "downloading"
        self._save_tasks()

        session = requests.Session()
        if task.proxy:
            session.proxies = {"http": task.proxy, "https": task.proxy}

        task._actual_url = self._resolve_url(task)
        save_path = task.save_path
        os.makedirs(os.path.dirname(save_path), exist_ok=True)

        # 探测文件大小
        total_size = 0
        accept_ranges = "none"
        try:
            head = session.head(
                task._actual_url, allow_redirects=True, timeout=self.config["timeout"]
            )
            head.raise_for_status()
            total_size = int(head.headers.get("Content-Length", 0))
            accept_ranges = head.headers.get("Accept-Ranges", "none")
        except Exception as e:
            print(f"[!] HEAD 探测失败 ({e})，将尝试直接下载")

        task.total = total_size
        self._save_tasks()

        # 已有完整文件，跳过
        if (
            total_size > 0
            and os.path.exists(save_path)
            and os.path.getsize(save_path) == total_size
        ):
            print(f"[✓] 已存在完整文件: {save_path}")
            task.status = "completed"
            task.progress = total_size
            self._save_tasks()
            return

        # 单线程回退（不支持 Range、文件过小或线程数为1）
        if total_size == 0 or accept_ranges != "bytes" or task.threads <= 1:
            print(f"[i] 使用单线程下载: {task._actual_url}")
            self._download_single(task, session)
            return

        # 多线程分块
        thread_count = min(task.threads, max(1, total_size // (1024 * 1024)))
        chunk_size = total_size // thread_count
        part_files = []
        lock = threading.Lock()

        try:
            with tqdm(
                total=total_size,
                unit="B",
                unit_scale=True,
                desc=os.path.basename(save_path),
            ) as pbar:
                # 先把已有主文件大小计入进度（避免重复计数）
                if os.path.exists(save_path):
                    pbar.update(os.path.getsize(save_path))

                threads_list = []
                for i in range(thread_count):
                    start = i * chunk_size
                    end = (
                        start + chunk_size - 1
                        if i < thread_count - 1
                        else total_size - 1
                    )
                    part_path = f"{save_path}.part{i}"
                    part_files.append(part_path)

                    # 该分块已存在且大小足够，视为已完成
                    if os.path.exists(part_path) and os.path.getsize(part_path) >= (
                        end - start + 1
                    ):
                        with lock:
                            pbar.update(end - start + 1)
                        continue

                    t = threading.Thread(
                        target=self._download_chunk,
                        args=(task, start, end, part_path, session, pbar, lock),
                    )
                    t.daemon = True
                    t.start()
                    threads_list.append(t)

                for t in threads_list:
                    t.join()

                if self.stop_event.is_set():
                    task.status = "failed"
                    task.error = "用户中断"
                    self._save_tasks()
                    return

            # 合并分块
            print(f"[i] 合并分块 -> {save_path}")
            with open(save_path, "wb") as outfile:
                for part_path in part_files:
                    if os.path.exists(part_path):
                        with open(part_path, "rb") as infile:
                            outfile.write(infile.read())
                        os.remove(part_path)

            task.status = "completed"
            task.progress = total_size
            task.finished_at = time.time()
            self._save_tasks()
            print(f"[✓] 下载完成: {save_path}")

        except Exception as e:
            # 服务器不支持 Range，回退到单线程断点续传
            if "SERVER_NO_RANGE" in str(e):
                print(f"[i] 服务器不支持分块，回退单线程: {task._actual_url}")
                self._download_single(task, session)
            else:
                task.status = "failed"
                task.error = str(e)
                self._save_tasks()
                print(f"[-] 下载失败: {task.url} -> {e}")

    def _download_single(self, task, session):
        """单线程下载，支持断点续传"""
        save_path = task.save_path
        resume_pos = os.path.getsize(save_path) if os.path.exists(save_path) else 0
        headers = {}
        if resume_pos > 0:
            headers["Range"] = f"bytes={resume_pos}-"

        try:
            resp = session.get(
                task._actual_url,
                headers=headers,
                stream=True,
                timeout=self.config["timeout"],
            )
            resp.raise_for_status()

            mode = "ab" if resume_pos > 0 else "wb"
            total = int(resp.headers.get("Content-Length", 0)) + resume_pos

            with (
                open(save_path, mode) as f,
                tqdm(
                    total=total,
                    initial=resume_pos,
                    unit="B",
                    unit_scale=True,
                    desc=os.path.basename(save_path),
                ) as pbar,
            ):
                for chunk in resp.iter_content(chunk_size=8192):
                    if self.stop_event.is_set():
                        return
                    if chunk:
                        f.write(chunk)
                        pbar.update(len(chunk))

            task.status = "completed"
            task.progress = total
            task.finished_at = time.time()
            self._save_tasks()
            print(f"[✓] 下载完成: {save_path}")
        except Exception as e:
            task.status = "failed"
            task.error = str(e)
            self._save_tasks()
            print(f"[-] 下载失败: {task.url} -> {e}")

    def _worker(self):
        while not self.stop_event.is_set():
            try:
                task = self.task_queue.get(timeout=1)
            except queue.Empty:
                continue
            try:
                self._download_file(task)
            except Exception as e:
                task.status = "failed"
                task.error = str(e)
                self._save_tasks()
                print(f"[-] 任务异常: {task.url} -> {e}")
            finally:
                self.task_queue.task_done()

    def start(self, num_workers=None):
        if num_workers is None:
            num_workers = self.config["threads"]

        self._load_tasks()
        os.makedirs(self.config["download_dir"], exist_ok=True)

        workers = []
        for _ in range(num_workers):
            t = threading.Thread(target=self._worker, daemon=True)
            t.start()
            workers.append(t)

        print(f"[i] 下载器启动，并发工作线程: {num_workers}")
        print(f"[i] 下载目录: {os.path.abspath(self.config['download_dir'])}")
        if self.config["mirror"]:
            print(f"[i] 镜像前缀: {self.config['mirror']}")
        if self.config["proxy"]:
            print(f"[i] 代理: {self.config['proxy']}")
        print("[i] 按 Ctrl+C 可安全停止")

        try:
            self.task_queue.join()
        except KeyboardInterrupt:
            print("\n[!] 正在停止所有任务...")
            self.stop_event.set()

        for t in workers:
            t.join(timeout=2)

        print("\n=== 下载摘要 ===")
        for t in self.tasks:
            icon = (
                "✓"
                if t.status == "completed"
                else ("✗" if t.status == "failed" else "○")
            )
            print(
                f"{icon} {t.status:10s} {os.path.basename(t.save_path)} "
                f"({t.progress}/{t.total} bytes)"
            )


def main():
    downloader = GitHubDownloader()

    if len(sys.argv) < 2:
        print("用法: python3 github_downloader.py <URL> [保存文件名]")
        print()
        print("示例：")
        print(
            "  python3 github_downloader.py https://github.com/user/repo/archive/refs/heads/main.zip myrepo.zip"
        )
        print(
            "  python3 github_downloader.py https://raw.githubusercontent.com/user/repo/main/README.md"
        )
        print()
        print("首次运行会生成 config.json,你可以编辑它设置镜像/代理。")
        downloader.save_config()
        return

    url = sys.argv[1]
    save_name = sys.argv[2] if len(sys.argv) > 2 else None

    downloader.add_task(url, save_name)
    downloader.save_config()
    downloader.start()


if __name__ == "__main__":
    main()
