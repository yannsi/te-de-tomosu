# 手でともす（te-de-tomosu）

カメラに手をかざすと、USBでつないだ Raspberry Pi Pico W が動きます。

- **パー** … Pico W の基板のLEDがつく
- **グー** … LEDが消える
- **つまんで左右に動かす** … GP15 につないだサーボが 0〜180度 回る

手の読み取りには部品「[手を読む](https://github.com/yannsi/te-yomi)」を使っています。
映像は端末の中だけで処理し、どこにも送りません。

## 用意するもの

- Raspberry Pi Pico W（MicroPython を入れたもの）
- USBの線（スマホでつなぐときは USB-C や microUSB の OTG 変換も）
- パソコンの Chrome、または Android の Chrome（148 以降）
- サーボ SG90 など（なくても LED だけで遊べます）

## 1. Pico W の準備

1. Thonny で Pico W を開く
   1. Pico W をUSBでパソコンにつなぎ、Thonny を起動する
   2. Thonny の右下に出ている文字（はじめは「Local Python 3」など）をクリックし、
      **「MicroPython (Raspberry Pi Pico)」** を選ぶ
      （同じ設定は、メニューの「ツール」→「オプション」→「インタープリター」でもできます）
   3. 下の「シェル」に `>>>` が出たら、つながっています
   - **MicroPython がまだ入っていないとき**（一覧に出ない・`>>>` が出ない）：
     Pico W の **BOOTSEL** ボタンを押したままUSBを挿し直す →
     「インタープリター」の画面の右下にある「MicroPython をインストールまたは更新」を押す →
     種類で **Raspberry Pi Pico W** を選んで「インストール」 → 終わったら上の 2 からやり直す
2. `pico/main.py` の中身を貼りつけ、Pico W に **main.py** という名前で保存
   - 「ファイル」→「新規」で白紙を開いて貼りつける →「ファイル」→「保存」→
     「どこに保存しますか」で **Raspberry Pi Pico** を選ぶ → 名前に `main.py` と入れて OK
3. Pico W を挿し直す → 基板のLEDが3回点滅したら準備できています

> Thonny を開いたままだと、Chrome から Pico W につなげません。Thonny は閉じてください。

## 2. ページを開く

1. `index.html` を開く（GitHub Pages で公開すると、スマホからも開けます）
2. 「① Pico W につなぐ」→ 出てきた一覧から Pico を選ぶ
3. 「② カメラをはじめる」→ 手をパーにする

Pico W をつながなくても、画面の右上の電球で動きを試せます。

## サーボのつなぎ方（第2段階）

| サーボの線 | Pico W |
|---|---|
| 茶（GND） | GND（38番ピン） |
| 赤（電源） | VBUS（40番ピン、5V） |
| 橙（信号） | GP15（20番ピン） |

## Pico W に送っている命令

1行ずつ文字で送っています。Thonny のシェルから打っても同じように動きます。

| 命令 | すること |
|---|---|
| `L1` / `L0` | LEDをつける / 消す |
| `A90` | サーボを90度に |
| `?` | 「OK」と返す |

## うまくいかないとき

- **Arch Linux で一覧に出ない・開けない**：自分を `uucp` グループに入れて、ログインし直す
  （`sudo usermod -aG uucp $USER`）
- **一覧に何も出ない**：MicroPython が入っているか、USBの線が充電専用でないかを確かめる
- **LEDが3回点滅しない**：main.py という名前で保存できているかを確かめる
