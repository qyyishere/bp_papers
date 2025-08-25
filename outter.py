from config import config,Result
def text_printer(content_list:list['Result']):
    out_file = "out_file.out"
    assert "pdf" in config.keys()
    if "out_file" in config["pdf"].keys():
        out_file = config["pdf"]["out_file"]

    with open(out_file,"w",encoding="utf-8") as f:
        for content in content_list:    
            f.write(f"# Title: {content.title}===============")
            f.write("\n")
            f.write(f"{content.summary}")
            f.write("\n\n")