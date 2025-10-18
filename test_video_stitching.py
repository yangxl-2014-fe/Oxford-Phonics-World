# -*- coding: utf-8 -*-

# @File        :   test_video_stitching.py
# @Description :   使用 moviepy 拼接多个 mp4 视频
# @Time        :   2024/08/19 10:51:02
# @Author      :   Xuelian.Yang
# @Contact     :   Xuelian.Yang@geely.com

"""
# pip install -U moviepy -i http://mirrors.aliyun.com/pypi/simple/ --trusted-host mirrors.aliyun.com
#   moviepy 2.2.1 版本存在内部导入错误
# conda install -c conda-forge moviepy
pip install moviepy==1.0.3 -i http://mirrors.aliyun.com/pypi/simple/ --trusted-host mirrors.aliyun.com
"""

# here put the import lib
import glob
import logging
import os.path as osp
import sys
import time

from moviepy.editor import VideoFileClip, concatenate_videoclips

sys.path.append(osp.join(osp.dirname(__file__), '../'))
from common.util import *


def concatenate_videos(output_path, input_paths):
    clips = [VideoFileClip(path) for path in input_paths]
    final_clip = concatenate_videoclips(clips, method="compose")
    final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac")
    d_print(f'writing {output_path}', 'red')


def get_mp4_files():
    # files = sorted(glob.glob("E:/yzh/幼小衔接班/拼音/*.mp4"))

    # files = sorted(glob.glob("/home/v2x/Oxford-Phonics-World/牛津自然拼读世界全套视频+电子书/第1级/Oxford Phonics World_1_Video/*.mp4"))
    # files = sorted(glob.glob("/home/v2x/Oxford-Phonics-World/牛津自然拼读世界全套视频+电子书/第2级/Oxford Phonics World_2_SB_Video/*.mp4"))
    # files = sorted(glob.glob("/home/v2x/Oxford-Phonics-World/牛津自然拼读世界全套视频+电子书/第3级/Oxford_Phonics_World_3_Video/*.mp4"))
    # files = sorted(glob.glob("/home/v2x/Oxford-Phonics-World/牛津自然拼读世界全套视频+电子书/第4级/Oxford Phonics World_4_SB_Video/*.mp4"))
    files = sorted(glob.glob("/home/v2x/Oxford-Phonics-World/牛津自然拼读世界全套视频+电子书/第5级/Oxford_Phonics_World_5_SB_Video/Oxford Phonics World_5_SB_Video/*.mp4"))

    n_sz = len(files)
    for idx, item in enumerate(files):
        d_print(f'[{idx:2d} / {n_sz}] : {item}')
    return files


if __name__ == '__main__':
    time_beg = time.time()
    this_filename = osp.basename(__file__)
    setup_log(this_filename)

    mp4_list = get_mp4_files()
    out_file = "E:/yzh/幼小衔接班/pinyin_full.mp4"

    # out_file = "/home/v2x/Oxford-Phonics-World/牛津自然拼读世界全套视频+电子书/Oxford_Phonics_World_1_Video_full.mp4"
    # out_file = "/home/v2x/Oxford-Phonics-World/牛津自然拼读世界全套视频+电子书/Oxford_Phonics_World_2_SB_Video_full.mp4"
    # out_file = "/home/v2x/Oxford-Phonics-World/牛津自然拼读世界全套视频+电子书/Oxford_Phonics_World_3_Video_full.mp4"
    # out_file = "/home/v2x/Oxford-Phonics-World/牛津自然拼读世界全套视频+电子书/Oxford_Phonics_World_4_SB_Video_full.mp4"
    out_file = "/home/v2x/Oxford-Phonics-World/牛津自然拼读世界全套视频+电子书/Oxford_Phonics_World_5_SB_Video_full.mp4"

    concatenate_videos(out_file, mp4_list)

    time_end = time.time()
    logging.warning(f'{this_filename} elapsed {time_end - time_beg} seconds')
    d_print(f'{this_filename} elapsed {time_end - time_beg} seconds', 'yellow')
