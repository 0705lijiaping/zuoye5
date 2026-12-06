my_songs = {'晴天', '稻香', '七里香', '夜曲', '后来'}
friend_songs = {'晴天', '稻香', '起风了', '反方向的钟', '告白气球'}


def show(title, songs, empty='暂无歌曲'):
    print('\n' + title)
    if not songs:
        print(empty)
    for i, song in enumerate(sorted(songs), 1):
        print(f'{i}. {song}')
    print(f'共 {len(songs)} 首')


def compare(a, b):
    show('共同歌曲', a & b, '暂无共同歌曲')
    show('我的独有歌曲（推荐给同伴）', a - b, '暂无独有歌曲')
    show('同伴独有歌曲（推荐给我）', b - a, '暂无独有歌曲')
    show('合并歌单', a | b)


def tests():
    a = {'晴天', '稻香', '夜曲'}
    before = len(a)
    a.add('晴天')
    ok1 = len(a) == before
    print('测试一：重复添加前', before, '首，添加后', len(a), '首')
    b = {'后来', '起风了', '七里香'}
    common = a & b
    show('测试二：共同歌曲', common, '暂无共同歌曲')
    ok2 = not common
    c = {'夜曲', '稻香', '晴天'}
    ok3 = a == c
    print('测试三：歌曲相同、填写顺序不同，', '歌单相同' if ok3 else '歌单不同')
    for i, ok in enumerate([ok1, ok2, ok3], 1):
        print(f'测试{i}：' + ('通过' if ok else '失败'))
    print(f'共3项，通过{sum([ok1, ok2, ok3])}项')


if __name__ == '__main__':
    while True:
        print('\n========== 歌单碰撞 ==========' )
        print('1. 查看双方歌单\n2. 添加推荐歌曲\n3. 移除歌曲\n4. 比较双方歌单\n5. 查询指定歌曲\n6. 判断歌单是否相同\n7. 查看合并歌单及总数\n8. 运行功能测试\n0. 退出程序')
        choice = input('请输入功能编号：').strip()
        if choice == '1':
            show('我的歌单：晚风与回忆', my_songs)
            show('同伴歌单：耳机里的青春', friend_songs)
        elif choice == '2':
            song = input('请输入推荐歌曲：').strip()
            if not song:
                print('歌名不能为空')
            elif song in my_songs:
                print('歌曲已存在，数量不变')
            else:
                my_songs.add(song)
                print('添加成功：' + song)
            show('添加后的歌单', my_songs)
        elif choice == '3':
            song = input('请输入要移除的歌曲：').strip()
            if song in my_songs:
                my_songs.discard(song)
                print('移除成功：' + song)
            else:
                print('歌单中没有这首歌')
            show('移除后的歌单', my_songs)
        elif choice == '4':
            compare(my_songs, friend_songs)
        elif choice == '5':
            song = input('请输入查询歌曲：').strip()
            print(song + (' 在我的歌单中' if song in my_songs else ' 不在我的歌单中'))
        elif choice == '6':
            print('两份歌单相同' if my_songs == friend_songs else '两份歌单不同')
        elif choice == '7':
            show('合并歌单', my_songs | friend_songs)
        elif choice == '8':
            tests()
        elif choice == '0':
            print('再见！')
            break
        else:
            print('请输入正确的功能编号')
