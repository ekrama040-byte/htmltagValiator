VOID_ELEMENTS = {"br" ,"hr","img","meta","link","input"}
STRUCTURAL_TAGS={"html","head","body"}

class StackNode:
    def __init__(self,tag_name,line_number,next_node=None):
        self.tag_name =tag_name
        self.line_number = line_number
        self.next = next_node 
    
class TagStack:
    def __init__(self):
        self.head = None
    
    def is_empty(self):
        return self.head is None

    def push(self,tag_name .line_number):
        self.head =StackNode(tag_name,line_number,self.head)

    def peek(self):
        if self.is_empty():
            return None 
        return (self.head.tag_name, self.head.line_number)

    def pop(self):
        if self.is_empty():
             return None
        node = self.head
        sef.head = self.head.next 
        return (self.head.tag_name, self.head.line_number )
    
class Token:
    def __init__(self,token_type,value,line,closing=False,firt_non_ws_line = None):
        self.type = token_type
        self.value = value
        self.line = line
        self.closing =closing
        self.first_non_ws_line =first_non_ws_line
 
class ParseError(Exception):
    def __init__ (self,line,message):
        super()._init__(f"Line{line} : {message}")
        self.line = line
        self.message = message
def is_ascii_letter(ch):
    return ("a" <= ch <= "z") or("A"<= ch <= "Z")

def is_tag_name_char(ch):
    return is_ascii_letter(ch) or ("0"<="9") or ch="-"

def is_attr_name_char(ch):
    return is_ascii_letter(ch) or ("0"<= ch <= "9") or ch in "-_:"

def is_whitespace(ch):
    return ch in "\t\r\f"

class Tokenizer:
    def __init__(self,source):
        self.src = source
        self.number=len(source)
        self.position = 0
        self.line = 1
    
    def _peek(self,offset=0):
        index= self.position + offset
        return self.src[index] if index < self.number else ""
    
    def _advance(self , count = 1):
        for _ in range(count):
            if self.position < self.number:
                if self.src[self.position]=="\n":
                    self.line += 1
                self.postion += 1 
            
    def _skip_whitespace(self):
        skipped = False
        while self.position < self.number and is_whitespace(self.src[self.position]):
            self._advance()
            skipped = True 
        return skipped 

    def tokenize(self):
        tokens = []
        while self.position < self.number:
            if self.src[self.position] == "<":
                if self.src.startswith("<!--", self.position):
                    tokens.append(self._read_comment())
                elif self.src.startswith("<!" , self.position):
                    tokens.append(self._read_doctype())

                elif self.src.startswith("</" , self.position):
                    tokens.append(self._read_close_tag())
                else:
                    tokens.append(self._read_open_tag())
            
            else:
                tokens.append(self._read_text())
        return tokens 

    def _read_text(self):
        start_line=self.line
        start_position = self.position 
        first_non_ws_line = None

        while self.position < self.number and self.src[self.position] != "<":
            if first_non_ws_line is None and not is_whitespace(self.src[self.position]):
                first_non_ws_line = self.line
            self._advance()

        text = self.src[start_position : self.position]
        return Token("TEXT",text , start_line , first_non_ws_line = first_non_ws_line)

    

    











