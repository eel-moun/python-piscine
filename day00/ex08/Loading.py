
def ft_tqdm(lst: range) -> None:
    """
    Docstring for ft_tqdm
    
    :param lst: give it a list to iterate on and gives progress
    :type lst: range
    """
    total = len(lst)
    bar_width = 100
    
    for i, item in enumerate(lst):
        progress = (i + 1) / total
        percent = int(progress * 100)
        filled_length = int(bar_width * progress)

        bar = "=" * (filled_length - 1)  + ">" + " " * (bar_width - filled_length) 
        print(f"\r{percent}%[{bar}] | {i + 1}/{total}", end="", flush=True)
        
        yield item
