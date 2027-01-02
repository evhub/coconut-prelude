#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc1c994e8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/JavaScript/Parser/Lexer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.JavaScript.Parser.Lexer: finds the tokens of a source. Whether a /
divides or starts a regular expression depends on what's before it, which this
decides better than Haskell's does: after if (x), and after the end of a block,
it's a regular expression, and after x++ it divides.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import re  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Language.JavaScript.Parser.SrcLocation import TokenPn  #12 (line in Coconut source)
from prelude.Language.JavaScript.Parser.SrcLocation import TokenPosn  #12 (line in Coconut source)
from prelude.Language.JavaScript.Parser.SrcLocation import moved  #12 (line in Coconut source)
from prelude.Language.JavaScript.Parser.SrcLocation import tokenPosnEmpty  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.JavaScript.Parser.Token")  # NOQA (most of them are used)  #18 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import *  # NOQA (most of them are used)  #18 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (most of them are used)  #18 (line in Coconut source)


keywords: T.Mapping[str, T.Any] = {  #21 (line in Coconut source)
    "async": AsyncToken, "await": AwaitToken, "break": BreakToken, "case": CaseToken,  #22 (line in Coconut source)
    "catch": CatchToken,  #23 (line in Coconut source)
    "class": ClassToken,  #24 (line in Coconut source)
    "const": ConstToken,  #25 (line in Coconut source)
    "continue": ContinueToken,  #26 (line in Coconut source)
    "debugger": DebuggerToken,  #27 (line in Coconut source)
    "default": DefaultToken,  #28 (line in Coconut source)
    "delete": DeleteToken,  #29 (line in Coconut source)
    "do": DoToken,  #30 (line in Coconut source)
    "else": ElseToken, "enum": EnumToken, "export": ExportToken, "extends": ExtendsToken,  #31 (line in Coconut source)
    "false": FalseToken,  #32 (line in Coconut source)
    "finally": FinallyToken,  #33 (line in Coconut source)
    "for": ForToken,  #34 (line in Coconut source)
    "function": FunctionToken,  #35 (line in Coconut source)
    "from": FromToken, "if": IfToken, "import": ImportToken, "in": InToken,  #36 (line in Coconut source)
    "instanceof": InstanceofToken, "let": LetToken, "new": NewToken, "null": NullToken,  #37 (line in Coconut source)
    "of": OfToken, "return": ReturnToken, "static": StaticToken, "super": SuperToken,  #38 (line in Coconut source)
    "switch": SwitchToken, "this": ThisToken, "throw": ThrowToken, "true": TrueToken,  #39 (line in Coconut source)
    "try": TryToken, "typeof": TypeofToken, "var": VarToken, "void": VoidToken,  #40 (line in Coconut source)
    "while": WhileToken, "with": WithToken, "yield": YieldToken, "as": AsToken,  #41 (line in Coconut source)
    "get": GetToken,  #42 (line in Coconut source)
    "set": SetToken,  #43 (line in Coconut source)
    "implements": FutureToken,  #44 (line in Coconut source)
    "interface": FutureToken,  #45 (line in Coconut source)
    "package": FutureToken,  #46 (line in Coconut source)
    "private": FutureToken,  #47 (line in Coconut source)
    "protected": FutureToken,  #48 (line in Coconut source)
    "public": FutureToken}  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)

symbols: T.Mapping[str, T.Any] = {  #52 (line in Coconut source)
    ";": SemiColonToken, ",": CommaToken, "?": HookToken, ":": ColonToken, "||": OrToken,  #53 (line in Coconut source)
    "&&": AndToken, "|": BitwiseOrToken, "^": BitwiseXorToken, "&": BitwiseAndToken,  #54 (line in Coconut source)
    "=>": ArrowToken, "===": StrictEqToken, "==": EqToken, "*=": TimesAssignToken,  #55 (line in Coconut source)
    "/=": DivideAssignToken,  #56 (line in Coconut source)
    "%=": ModAssignToken,  #57 (line in Coconut source)
    "+=": PlusAssignToken,  #58 (line in Coconut source)
    "-=": MinusAssignToken,  #59 (line in Coconut source)
    "<<=": LshAssignToken,  #60 (line in Coconut source)
    ">>=": RshAssignToken,  #61 (line in Coconut source)
    ">>>=": UrshAssignToken,  #62 (line in Coconut source)
    "&=": AndAssignToken,  #63 (line in Coconut source)
    "^=": XorAssignToken,  #64 (line in Coconut source)
    "|=": OrAssignToken,  #65 (line in Coconut source)
    "=": SimpleAssignToken,  #66 (line in Coconut source)
    "!==": StrictNeToken,  #67 (line in Coconut source)
    "!=": NeToken,  #68 (line in Coconut source)
    "<<": LshToken,  #69 (line in Coconut source)
    "<=": LeToken,  #70 (line in Coconut source)
    "<": LtToken,  #71 (line in Coconut source)
    ">>>": UrshToken,  #72 (line in Coconut source)
    ">>": RshToken,  #73 (line in Coconut source)
    ">=": GeToken,  #74 (line in Coconut source)
    ">": GtToken,  #75 (line in Coconut source)
    "++": IncrementToken,  #76 (line in Coconut source)
    "--": DecrementToken,  #77 (line in Coconut source)
    "+": PlusToken,  #78 (line in Coconut source)
    "-": MinusToken, "*": MulToken, "/": DivToken, "%": ModToken, "!": NotToken,  #79 (line in Coconut source)
    "~": BitwiseNotToken, "...": SpreadToken, ".": DotToken, "[": LeftBracketToken,  #80 (line in Coconut source)
    "]": RightBracketToken,  #81 (line in Coconut source)
    "{": LeftCurlyToken,  #82 (line in Coconut source)
    "}": RightCurlyToken,  #83 (line in Coconut source)
    "(": LeftParenToken,  #84 (line in Coconut source)
    ")": RightParenToken}  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)

_SPACE = "[\\t-\\r \\xa0\\u1680\\u180e\\u2000-\\u200a\\u2028\\u2029\\u202f\\u205f\\u3000\\ufeff]+"  #88 (line in Coconut source)
_STRINGS = (  #89 (line in Coconut source)
    r"""'(?:[^'\\\n\r]|\\(?:\r\n|[\s\S]))*'?|"(?:[^"\\\n\r]|\\(?:\r\n|[\s\S]))*"?""")  #90 (line in Coconut source)
_TEMPLATE = r"(?:\$(?!\{)|\\[\s\S]|[^\\`$])*"  #92 (line in Coconut source)

_SYMBOL = "|".join([re.escape(s) for s in sorted(symbols, key=len, reverse=True)])  #94 (line in Coconut source)

_REGEX = (  #96 (line in Coconut source)
    r"/(?![*/])(?:\\[^\n\r]|\[(?:\\[^\n\r]|[^\]\\\n\r])*\]|[^\\/\[\n\r])+/[A-Za-z]*")  #97 (line in Coconut source)

#: What can come after something that can be divided, and after anything else.
_DIVIDE, _REG = (  #101 (line in Coconut source)
    re.compile("|".join([  #102 (line in Coconut source)
        f"(?P<space>{_SPACE})",  #103 (line in Coconut source)
        r"(?P<comment>//[^\n\r\u2028\u2029]*|/\*[\s\S]*?\*/)",  #104 (line in Coconut source)
        r"(?P<word>(?:[^\W\d]|\$|\\u[0-9a-fA-F]{4})(?:[\w$\u200c\u200d]|\\u[0-9a-fA-F]{4})*)",  #105 (line in Coconut source)
        f"(?P<string>{_STRINGS})",  #106 (line in Coconut source)
        r"(?P<hex>0[xX][0-9a-fA-F]+)",  #107 (line in Coconut source)
        r"(?P<octal>0[0-7]+)",  #108 (line in Coconut source)
        r"(?P<decimal>0[bB][01]+|0[oO][0-7]+|(?:(?:0|[1-9][0-9]*)(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?)",  #109 (line in Coconut source)
        *regex,  #110 (line in Coconut source)
        f"(?P<whole>`{_TEMPLATE}`)",  #111 (line in Coconut source)
        f"(?P<head>`{_TEMPLATE}\\$\\{{)",  #112 (line in Coconut source)
        f"(?P<symbol>{_SYMBOL})"]))  #113 (line in Coconut source)
    for regex in ((), (f"(?P<regex>{_REGEX})",)))  #115 (line in Coconut source)

#: What can come after the } of an expression in a template.
_IN_TEMPLATE = re.compile(f"(?P<middle>{_TEMPLATE}\\$\\{{)|(?P<tail>{_TEMPLATE}`)")  #119 (line in Coconut source)

_MAKERS: T.Mapping[str, T.Any] = {  #121 (line in Coconut source)
    "space": WsToken,  #122 (line in Coconut source)
    "comment": CommentToken,  #123 (line in Coconut source)
    "string": StringToken,  #124 (line in Coconut source)
    "hex": HexIntegerToken,  #125 (line in Coconut source)
    "octal": OctalToken, "decimal": DecimalToken, "regex": RegExToken,  #126 (line in Coconut source)
    "whole": NoSubstitutionTemplateToken, "head": TemplateHeadToken,  #127 (line in Coconut source)
    "middle": TemplateMiddleToken, "tail": TemplateTailToken}  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


class _State(_coconut.NamedTuple("_State", [("at", 'int'), ("place", '(_coconut.typing.Tuple[int, int])'), ("last", 'T.Any'), ("value", '_coconut.typing.Optional[bool]'), ("brackets", 'T.Any'), ("objects", 'bool')])):  #132 (line in Coconut source)
    """
    Where the lexer is: the last token's type, whether a / divides what's
    before it, and for each bracket that's open, whether it will after that
    bracket's end, or None for one of a template, after whose } there's
    more of the template, for which that whether is None too. A ? is there too, as "?",
    until its : comes. For a { that's an object's, objects is True.
    """  #146 (line in Coconut source)


    #: Words whose ( ) isn't an expression.
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('at', 'place', 'last', 'value', 'brackets', 'objects')  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        at: int  #132 (line in Coconut source)
        place: (_coconut.typing.Tuple[int, int])  #132 (line in Coconut source)
        last: T.Any  #132 (line in Coconut source)
        value: _coconut.typing.Optional[bool]  #132 (line in Coconut source)
        brackets: T.Any  #132 (line in Coconut source)
        objects: bool  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (at, place, last, value, brackets, objects,) = _coconut.data_field_getters(6)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('at', 'place', 'last', 'value', 'brackets', 'objects'))  #132 (line in Coconut source)

_CONDITIONS = (IfToken, WhileToken, ForToken, WithToken)  #150 (line in Coconut source)

#: What a { that starts an object can be after. Others start a block.
_BEFORE_OBJECT = (  #153 (line in Coconut source)
    LeftParenToken, LeftBracketToken, CommaToken, HookToken, ReturnToken, ThrowToken,  #154 (line in Coconut source)
    InToken,  #155 (line in Coconut source)
    InstanceofToken,  #156 (line in Coconut source)
    OfToken,  #157 (line in Coconut source)
    TypeofToken,  #158 (line in Coconut source)
    VoidToken,  #159 (line in Coconut source)
    DeleteToken,  #160 (line in Coconut source)
    NewToken,  #161 (line in Coconut source)
    CaseToken,  #162 (line in Coconut source)
    YieldToken,  #163 (line in Coconut source)
    AwaitToken,  #164 (line in Coconut source)
    VarToken,  #165 (line in Coconut source)
    LetToken,  #166 (line in Coconut source)
    ConstToken,  #167 (line in Coconut source)
    SpreadToken,  #168 (line in Coconut source)
    TemplateHeadToken,  #169 (line in Coconut source)
    TemplateMiddleToken,  #170 (line in Coconut source)
    OrToken,  #171 (line in Coconut source)
    AndToken, *(  #172 (line in Coconut source)
        symbols[s]  #174 (line in Coconut source)
        for s in symbols  #175 (line in Coconut source)
        if s.endswith("=")  #176 (line in Coconut source)
        or s in ("|", "^", "&", "+", "-", "*", "/", "%", "<", ">", "!", "~")))  #177 (line in Coconut source)

#: What can be divided, besides what's in brackets.
_VALUES = (  #182 (line in Coconut source)
    IdentifierToken, DecimalToken, HexIntegerToken, OctalToken, StringToken, RegExToken,  #183 (line in Coconut source)
    NoSubstitutionTemplateToken,  #184 (line in Coconut source)
    TemplateTailToken,  #185 (line in Coconut source)
    NullToken,  #186 (line in Coconut source)
    TrueToken,  #187 (line in Coconut source)
    FalseToken,  #188 (line in Coconut source)
    ThisToken,  #189 (line in Coconut source)
    SuperToken,  #190 (line in Coconut source)
    AsToken,  #191 (line in Coconut source)
    GetToken,  #192 (line in Coconut source)
    SetToken,  #193 (line in Coconut source)
    FromToken,  #194 (line in Coconut source)
    AsyncToken,  #195 (line in Coconut source)
    StaticToken,  #196 (line in Coconut source)
    FutureToken)  #197 (line in Coconut source)


def _next_token(source: str, state: _coconut.typing.Optional[_State]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut.typing.Union[Token, str], bool]), _coconut.typing.Optional[_State]])]:  #201 (line in Coconut source)
    """
    The next token, or what's wrong, after which there's nothing more, and
    whether it's in an expression: if so, a { starts an object, rather than a
    block, and a function or class isn't a declaration.
    """  #206 (line in Coconut source)
    if state is None or state.at >= len(source):  #207 (line in Coconut source)
        return None  #208 (line in Coconut source)
    pattern = (  #209 (line in Coconut source)
        _IN_TEMPLATE if state.value is None  #210 (line in Coconut source)
        else _DIVIDE if state.value  #211 (line in Coconut source)
        else _REG)  #212 (line in Coconut source)
    found = pattern.match(source, state.at)  #214 (line in Coconut source)
    if found is None or found.lastgroup == "string" and not _closed(found.group()):  #215 (line in Coconut source)
        return ((  #216 (line in Coconut source)
                _lexical_error(  #218 (line in Coconut source)
                    moved(state.place, "" if found is None else found.group())),  #219 (line in Coconut source)
                False), None)  #221 (line in Coconut source)
    text = found.group()  #225 (line in Coconut source)
    token = _token(T.cast(str, found.lastgroup), TokenPn(state.at, *state.place), text)  #226 (line in Coconut source)
    place = moved(state.place, text)  #227 (line in Coconut source)
    if (isinstance)(token, (WsToken, CommentToken)):  #228 (line in Coconut source)
        return ((token, False), state._replace(at=found.end(), place=place))  #229 (line in Coconut source)
    value, brackets = _after(type(token), state)  #230 (line in Coconut source)
    return (  #231 (line in Coconut source)
        (token, state.objects or (  #232 (line in Coconut source)
            state.last in (ArrowToken, ExtendsToken)  #233 (line in Coconut source)
            and (isinstance)(token, (FunctionToken, ClassToken)))),  #234 (line in Coconut source)
        _State(  #236 (line in Coconut source)
            found.end(),  #237 (line in Coconut source)
            place,  #238 (line in Coconut source)
            type(token),  #239 (line in Coconut source)
            value,  #240 (line in Coconut source)
            brackets,  #241 (line in Coconut source)
            _objects(type(token), state)))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_token)  #201 (line in Coconut source)


def _closed(text: str) -> bool:  #247 (line in Coconut source)
    return len(text) > 1 and text[-1] == text[0]  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #247 (line in Coconut source)


def _lexical_error(place: (_coconut.typing.Tuple[int, int])) -> str:  #250 (line in Coconut source)
    return f"lexical error @ line {place[0]} and column {place[1]}"  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lexical_error)  #250 (line in Coconut source)


if TYPE_CHECKING:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    def _token(kind: str, position: TokenPosn, text: str) -> Token:  #254 (line in Coconut source)

        if kind == "word":  #256 (line in Coconut source)
            return (keywords.get(text, IdentifierToken)(position, text, ()))  #257 (line in Coconut source)
        if kind == "symbol":  #259 (line in Coconut source)
            return symbols[text](position, ())  #259 (line in Coconut source)
        return _MAKERS[kind](position, text, ())  #260 (line in Coconut source)


else:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    @_coconut_match_params('0 kind, position, text', {"kind": 'str', "position": 'TokenPosn', "text": 'str', "return": 'Token'})  #254 (line in Coconut source)
    def _token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #254 (line in Coconut source)
        if not _coconut_match_check_0:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                if _coconut_match_args[0] == "word":  #256 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #256 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #256 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_temp_0  #256 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_1  #256 (line in Coconut source)
                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                        _coconut_match_check_0 = True  #256 (line in Coconut source)
            if _coconut_match_check_0:  #256 (line in Coconut source)
                position = _coconut_match_set_name_position  #256 (line in Coconut source)
                text = _coconut_match_set_name_text  #256 (line in Coconut source)

                return _coconut_tail_call_of(keywords.get(text, IdentifierToken))(position, text, ())  #257 (line in Coconut source)

        if not _coconut_match_check_0:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                if _coconut_match_args[0] == "symbol":  #259 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #259 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #259 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_temp_2  #259 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_3  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_0 = True  #259 (line in Coconut source)
            if _coconut_match_check_0:  #259 (line in Coconut source)
                position = _coconut_match_set_name_position  #259 (line in Coconut source)
                text = _coconut_match_set_name_text  #259 (line in Coconut source)

                return _coconut_tail_call_of(symbols[text])(position, ())  #259 (line in Coconut source)

        if not _coconut_match_check_0:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #260 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #260 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #260 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_4  #260 (line in Coconut source)
                _coconut_match_set_name_position = _coconut_match_temp_5  #260 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_6  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_0 = True  #260 (line in Coconut source)
            if _coconut_match_check_0:  #260 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #260 (line in Coconut source)
                position = _coconut_match_set_name_position  #260 (line in Coconut source)
                text = _coconut_match_set_name_text  #260 (line in Coconut source)

                return _coconut_tail_call_of(_MAKERS[kind])(position, text, ())  #260 (line in Coconut source)



        if _coconut_match_check_0 is False:  #254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _token', _coconut_match_args, _coconut_match_kwargs)  #254 (line in Coconut source)




if TYPE_CHECKING:  #263 (line in Coconut source)
    def _objects(tp: T.Any, state: _State) -> bool:  #263 (line in Coconut source)
        """Whether a { after a token would start an object."""  #263 (line in Coconut source)

        _coconut_case_item_0 = tp  #266 (line in Coconut source)
        if _coconut.bool():  #266 (line in Coconut source)
            return state.brackets[:1] in (("?",), ("{",))  #266 (line in Coconut source)
        return tp in _BEFORE_OBJECT  #267 (line in Coconut source)


else:  #263 (line in Coconut source)
    @_coconut_match_params('0 tp, state', {"tp": 'T.Any', "state": '_State', "return": 'bool'})  #263 (line in Coconut source)
    def _objects(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)
        """Whether a { after a token would start an object."""  #263 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #263 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #263 (line in Coconut source)
        if not _coconut_match_check_1:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                if _coconut_match_args[0] == ColonToken:  #266 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #266 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_7  #266 (line in Coconut source)
                    if not _coconut_match_kwargs:  #266 (line in Coconut source)
                        _coconut_match_check_1 = True  #266 (line in Coconut source)
            if _coconut_match_check_1:  #266 (line in Coconut source)
                state = _coconut_match_set_name_state  #266 (line in Coconut source)

                return state.brackets[:1] in (("?",), ("{",))  #266 (line in Coconut source)

        if not _coconut_match_check_1:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #267 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #267 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #267 (line in Coconut source)
                if not _coconut_match_kwargs:  #267 (line in Coconut source)
                    _coconut_match_check_1 = True  #267 (line in Coconut source)
            if _coconut_match_check_1:  #267 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #267 (line in Coconut source)

                return tp in _BEFORE_OBJECT  #267 (line in Coconut source)



        if _coconut_match_check_1 is False:  #263 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _objects', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)




if TYPE_CHECKING:  #270 (line in Coconut source)
    def _after(tp: T.Any, state: _State) -> (_coconut.typing.Tuple[_coconut.typing.Optional[bool], T.Any]):  #270 (line in Coconut source)
        """Whether a / would divide a token, and the brackets that are still open."""  #270 (line in Coconut source)

        if _coconut.isinstance(state, _State) and _coconut.bool():  #273 (line in Coconut source)
            _coconut_case_brackets_0 = state.brackets  #273 (line in Coconut source)
            return (True, _coconut_case_brackets_0)  #273 (line in Coconut source)
        _coconut_case_item_1 = tp  #274 (line in Coconut source)
        if _coconut.isinstance(state, _State) and _coconut.bool():  #274 (line in Coconut source)
            last = state.last  #274 (line in Coconut source)
            _coconut_case_brackets_1 = state.brackets  #275 (line in Coconut source)
            return (False, (last not in _CONDITIONS, _coconut_case_brackets_1))  #275 (line in Coconut source)
        _coconut_case_item_2 = tp  #277 (line in Coconut source)
        if _coconut.bool():  #279 (line in Coconut source)
            return (  #279 (line in Coconut source)
                False,  #278 (line in Coconut source)
                ("{" if state.objects else "", state.brackets))  #279 (line in Coconut source)
        _coconut_case_item_3 = tp  #281 (line in Coconut source)
        if _coconut.bool():  #281 (line in Coconut source)
            return (False, ("?", state.brackets))  #281 (line in Coconut source)
        _coconut_case_item_4 = tp  #282 (line in Coconut source)
        if _coconut.isinstance(state, _State) and _coconut.isinstance(state.brackets, _coconut.abc.Sequence) and not _coconut.isinstance(state.brackets, (_coconut.str, _coconut.bytes)) and _coconut.len(state.brackets) == 2 and _coconut.bool():  #282 (line in Coconut source)
            _coconut_case_item_5 = state.brackets[0]  # pyright: ignore[reportGeneralTypeIssues]  #282 (line in Coconut source)
            assert _coconut_case_item_5 == "?"  #282 (line in Coconut source)
            _coconut_case_brackets_2 = state.brackets[1]  # pyright: ignore[reportGeneralTypeIssues]  #282 (line in Coconut source)
            return (False, _coconut_case_brackets_2)  #282 (line in Coconut source)
        _coconut_case_item_6 = tp  #283 (line in Coconut source)
        if _coconut.bool():  #283 (line in Coconut source)
            return (False, (None, state.brackets))  #283 (line in Coconut source)
        _coconut_case_item_7 = tp  #284 (line in Coconut source)
        if _coconut.bool():  #284 (line in Coconut source)
            return (False, state.brackets)  #284 (line in Coconut source)
        _coconut_case_item_8 = tp  #285 (line in Coconut source)
        if _coconut.bool():  #285 (line in Coconut source)
            return (True, state.brackets[1])  #285 (line in Coconut source)
        if _coconut.isinstance(state, _State) and _coconut.isinstance(state.brackets, _coconut.abc.Sequence) and not _coconut.isinstance(state.brackets, (_coconut.str, _coconut.bytes)) and _coconut.len(state.brackets) == 2 and _coconut.bool():  #286 (line in Coconut source)
            _coconut_case_item_9 = state.brackets[0]  # pyright: ignore[reportGeneralTypeIssues]  #286 (line in Coconut source)
            assert _coconut_case_item_9 is None  #286 (line in Coconut source)
            _coconut_case_tp_0 = tp  #286 (line in Coconut source)
            _coconut_case_brackets_3 = state.brackets  #286 (line in Coconut source)
            if _coconut_case_tp_0 is RightCurlyToken:  #286 (line in Coconut source)
                return (None, _coconut_case_brackets_3)  #286 (line in Coconut source)
        if _coconut.isinstance(state, _State) and _coconut.isinstance(state.brackets, _coconut.abc.Sequence) and not _coconut.isinstance(state.brackets, (_coconut.str, _coconut.bytes)) and _coconut.len(state.brackets) == 2 and _coconut.bool():  #292 (line in Coconut source)
            _coconut_case_tp_1 = tp  #290 (line in Coconut source)
            value = state.brackets[0]  # pyright: ignore[reportGeneralTypeIssues]  #290 (line in Coconut source)
            _coconut_case_brackets_4 = state.brackets[1]  # pyright: ignore[reportGeneralTypeIssues]  #290 (line in Coconut source)
            if _coconut_case_tp_1 in (RightParenToken, RightCurlyToken):  #293 (line in Coconut source)
                return (bool(value), _coconut_case_brackets_4)  #295 (line in Coconut source)
        _coconut_case_state_0 = _coconut_sentinel  #297 (line in Coconut source)
        _coconut_case_tp_2 = tp  #297 (line in Coconut source)
        if _coconut_case_tp_2 in (IncrementToken, DecrementToken):  #297 (line in Coconut source)
            return (_coconut_case_state_0.value,  #298 (line in Coconut source)
                _coconut_case_state_0.brackets)  #299 (line in Coconut source)
        _coconut_case_state_1 = _coconut_sentinel  #301 (line in Coconut source)
        return (  #301 (line in Coconut source)
            tp in _VALUES or tp in (RightBracketToken, RightParenToken, RightCurlyToken),  #302 (line in Coconut source)
            _coconut_case_state_1.brackets)  #303 (line in Coconut source)


else:  #270 (line in Coconut source)
    @_coconut_match_params('0 tp, state', {"tp": 'T.Any', "state": '_State', "return": '(_coconut.typing.Tuple[_coconut.typing.Optional[bool], T.Any])'})  #270 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
        """Whether a / would divide a token, and the brackets that are still open."""  #270 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #270 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #270 (line in Coconut source)
        if not _coconut_match_check_2:  #273 (line in Coconut source)
            if not TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], _State if TYPE_CHECKING or _coconut_type(_State) is _coconut_type else _coconut_checkable(_State))) if _coconut_match_args_len == 2 else False  #273 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #273 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #273 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #273 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #273 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, _State if TYPE_CHECKING or _coconut_type(_State) is _coconut_type else _coconut_checkable(_State))):  #273 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _State and _coconut.len(_coconut_match_temp_8) == 6 else _coconut_match_data_fields(_coconut_match_temp_8, _State, '_State', 6)  #273 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[2] == DotToken):  #273 (line in Coconut source)
                            _coconut_match_set_name_brackets = _coconut_match_temp_9[4]  #273 (line in Coconut source)
                            if not _coconut_match_kwargs:  #273 (line in Coconut source)
                                _coconut_match_check_2 = True  #273 (line in Coconut source)
                if _coconut_match_check_2:  #273 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #273 (line in Coconut source)
                    brackets = _coconut_match_set_name_brackets  #273 (line in Coconut source)

                    return (True, brackets)  #273 (line in Coconut source)

        if not _coconut_match_check_2:  #274 (line in Coconut source)
            if _coconut_match_args_len == 2:  #274 (line in Coconut source)
                if _coconut_match_args[0] == LeftParenToken:  #274 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #274 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, _State if TYPE_CHECKING or _coconut_type(_State) is _coconut_type else _coconut_checkable(_State)):  #274 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _State and _coconut.len(_coconut_match_temp_10) == 6 else _coconut_match_data_fields(_coconut_match_temp_10, _State, '_State', 6)  #274 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #274 (line in Coconut source)
                            _coconut_match_set_name_last = _coconut_match_temp_11[2]  #274 (line in Coconut source)
                            _coconut_match_set_name_brackets = _coconut_match_temp_11[4]  #274 (line in Coconut source)
                            if not _coconut_match_kwargs:  #274 (line in Coconut source)
                                _coconut_match_check_2 = True  #274 (line in Coconut source)
            if _coconut_match_check_2:  #274 (line in Coconut source)
                last = _coconut_match_set_name_last  #274 (line in Coconut source)
                brackets = _coconut_match_set_name_brackets  #274 (line in Coconut source)

                return (False, (last not in _CONDITIONS, brackets))  #275 (line in Coconut source)

        if not _coconut_match_check_2:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                if _coconut_match_args[0] == LeftCurlyToken:  #277 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #277 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_12  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_2 = True  #277 (line in Coconut source)
            if _coconut_match_check_2:  #277 (line in Coconut source)
                state = _coconut_match_set_name_state  #277 (line in Coconut source)

                return (  #279 (line in Coconut source)
                    False,  #278 (line in Coconut source)
                    ("{" if state.objects else "", state.brackets))  #279 (line in Coconut source)

        if not _coconut_match_check_2:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                if _coconut_match_args[0] == HookToken:  #281 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #281 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_13  #281 (line in Coconut source)
                    if not _coconut_match_kwargs:  #281 (line in Coconut source)
                        _coconut_match_check_2 = True  #281 (line in Coconut source)
            if _coconut_match_check_2:  #281 (line in Coconut source)
                state = _coconut_match_set_name_state  #281 (line in Coconut source)

                return (False, ("?", state.brackets))  #281 (line in Coconut source)

        if not _coconut_match_check_2:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 2:  #282 (line in Coconut source)
                if _coconut_match_args[0] == ColonToken:  #282 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #282 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, _State if TYPE_CHECKING or _coconut_type(_State) is _coconut_type else _coconut_checkable(_State)):  #282 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _State and _coconut.len(_coconut_match_temp_14) == 6 else _coconut_match_data_fields(_coconut_match_temp_14, _State, '_State', 6)  #282 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #282 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15[4]  #282 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2) and (_coconut_match_temp_16[0] == "?"):  #282 (line in Coconut source)
                                _coconut_match_set_name_brackets = _coconut_match_temp_16[1]  #282 (line in Coconut source)
                                if not _coconut_match_kwargs:  #282 (line in Coconut source)
                                    _coconut_match_check_2 = True  #282 (line in Coconut source)
            if _coconut_match_check_2:  #282 (line in Coconut source)
                brackets = _coconut_match_set_name_brackets  #282 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #282 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==ColonToken, _State(_, _, _, _, ("?", brackets), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #282 (line in Coconut source)

                return (False, brackets)  #282 (line in Coconut source)

        if not _coconut_match_check_2:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                if _coconut_match_args[0] == TemplateHeadToken:  #283 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #283 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_17  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_2 = True  #283 (line in Coconut source)
            if _coconut_match_check_2:  #283 (line in Coconut source)
                state = _coconut_match_set_name_state  #283 (line in Coconut source)

                return (False, (None, state.brackets))  #283 (line in Coconut source)

        if not _coconut_match_check_2:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                if _coconut_match_args[0] == TemplateMiddleToken:  #284 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #284 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_18  #284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #284 (line in Coconut source)
                        _coconut_match_check_2 = True  #284 (line in Coconut source)
            if _coconut_match_check_2:  #284 (line in Coconut source)
                state = _coconut_match_set_name_state  #284 (line in Coconut source)

                return (False, state.brackets)  #284 (line in Coconut source)

        if not _coconut_match_check_2:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                if _coconut_match_args[0] == TemplateTailToken:  #285 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #285 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_19  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_2 = True  #285 (line in Coconut source)
            if _coconut_match_check_2:  #285 (line in Coconut source)
                state = _coconut_match_set_name_state  #285 (line in Coconut source)

                return (True, state.brackets[1])  #285 (line in Coconut source)

        if not _coconut_match_check_2:  #286 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #286 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #286 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #286 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #286 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #286 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, _State if TYPE_CHECKING or _coconut_type(_State) is _coconut_type else _coconut_checkable(_State))):  #286 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _State and _coconut.len(_coconut_match_temp_20) == 6 else _coconut_match_data_fields(_coconut_match_temp_20, _State, '_State', 6)  #286 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #286 (line in Coconut source)
                            _coconut_match_set_name_brackets = _coconut_match_temp_21[4]  #286 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[4]  #286 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2) and (_coconut_match_temp_22[0] is None):  #286 (line in Coconut source)
                                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                                    _coconut_match_check_2 = True  #286 (line in Coconut source)
                if _coconut_match_check_2:  #286 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #286 (line in Coconut source)
                    brackets = _coconut_match_set_name_brackets  #286 (line in Coconut source)
                    if tp is RightCurlyToken:  #286 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #286 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, _State(_, _, _, _, (None, _) as brackets, _) if tp is RightCurlyToken)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #286 (line in Coconut source)

                        return (  #288 (line in Coconut source)
                            None,  #287 (line in Coconut source)
                            brackets)  #288 (line in Coconut source)
                    else:  #286 (line in Coconut source)
                        _coconut_match_check_2 = False  #286 (line in Coconut source)
                        if not TYPE_CHECKING:  #286 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], _State if TYPE_CHECKING or _coconut_type(_State) is _coconut_type else _coconut_checkable(_State))) if _coconut_match_args_len == 2 else False  #286 (line in Coconut source)

        if not _coconut_match_check_2:  #290 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #290 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #290 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #290 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #290 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #290 (line in Coconut source)
                    if (not TYPE_CHECKING or  #290 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_23,  #291 (line in Coconut source)
                        _State if TYPE_CHECKING or _coconut_type(_State) is _coconut_type else _coconut_checkable(_State))):  #292 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _State and _coconut.len(_coconut_match_temp_23) == 6 else _coconut_match_data_fields(_coconut_match_temp_23, _State, '_State', 6)  #290 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #290 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_24[4]  #290 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 2):  #290 (line in Coconut source)
                                _coconut_match_set_name_value = _coconut_match_temp_25[0]  #290 (line in Coconut source)
                                _coconut_match_set_name_brackets = _coconut_match_temp_25[1]  #290 (line in Coconut source)
                                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                                    _coconut_match_check_2 = True  #290 (line in Coconut source)
                if _coconut_match_check_2:  #290 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #290 (line in Coconut source)
                    value = _coconut_match_set_name_value  #290 (line in Coconut source)
                    brackets = _coconut_match_set_name_brackets  #290 (line in Coconut source)
                    if tp in (RightParenToken, RightCurlyToken):  #293 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #290 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, _State(_, _, _, _, (value, brackets), _), if tp in (RightParenToken, RightCurlyToken))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #290 (line in Coconut source)

                        return (bool(value), brackets)  #295 (line in Coconut source)
                    else:  #293 (line in Coconut source)
                        _coconut_match_check_2 = False  #290 (line in Coconut source)

        if not _coconut_match_check_2:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #297 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #297 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_26  #297 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_27  #297 (line in Coconut source)
                if not _coconut_match_kwargs:  #297 (line in Coconut source)
                    _coconut_match_check_2 = True  #297 (line in Coconut source)
            if _coconut_match_check_2:  #297 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #297 (line in Coconut source)
                state = _coconut_match_set_name_state  #297 (line in Coconut source)
                if tp in (IncrementToken, DecrementToken):  #297 (line in Coconut source)

                    return (state.value,  #298 (line in Coconut source)
                        state.brackets)  #299 (line in Coconut source)
                else:  #297 (line in Coconut source)
                    _coconut_match_check_2 = False  #297 (line in Coconut source)

        if not _coconut_match_check_2:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #301 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #301 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_28  #301 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_29  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_2 = True  #301 (line in Coconut source)
            if _coconut_match_check_2:  #301 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #301 (line in Coconut source)
                state = _coconut_match_set_name_state  #301 (line in Coconut source)

                return (tp in _VALUES or tp in (RightBracketToken, RightParenToken, RightCurlyToken),  #302 (line in Coconut source)
                    state.brackets)  #303 (line in Coconut source)



        if _coconut_match_check_2 is False:  #270 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)




@_coconut_tco  #307 (line in Coconut source)
def _raw(source: str, expression: bool) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut.typing.Union[Token, str], bool])]:  #307 (line in Coconut source)
    """A source's tokens, and its space and comments as tokens of their own."""  #308 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(_next_token, source), _State(0, (1, 1), None, False, (), expression))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #307 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def alexTestTokeniser(source: str) -> Either[str, _coconut.typing.Sequence[Token]]:  #312 (line in Coconut source)
    """
    alexTestTokeniser :: String -> Either String [Token]
    -- a source's tokens, and its space and comments as tokens of their own
    """  #316 (line in Coconut source)
    _coconut_where_found_0 = [*map(_coconut.operator.itemgetter((0)), _raw(source, False)),]  #322 (line in Coconut source)


    if _coconut_where_found_0 and (isinstance)(_coconut_where_found_0[-1], str):  #319 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_found_0[-1])  #318 (line in Coconut source)
    return _coconut_tail_call_of(Right)(T.cast(T.Any, _coconut_where_found_0))  #320 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alexTestTokeniser)  #312 (line in Coconut source)


def lexemes(source: str, expression: bool=False) -> T.List[(_coconut.typing.Tuple[_coconut.Union[Token, str], bool])]:  #325 (line in Coconut source)
    """
    -- a source's tokens, each with the space and comments before it, until
    --  one that's wrong, whose error is last, or else a TailToken. An
    --  AutoSemiToken is for a new line after break, continue, or return. With
    --  each is whether it's in an expression, where a { starts an object, and
    --  functions and classes aren't declarations
    """  #332 (line in Coconut source)
    return [  #333 (line in Coconut source)
        (token, objects)  #334 (line in Coconut source)
        for _, token, _, objects in scan(  #335 (line in Coconut source)
            _joined, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #336 (line in Coconut source)
            (lambda: _raw(source, expression), lambda: ((TailToken(tokenPosnEmpty, ()), False),)))),  #337 (line in Coconut source)
            ((), None, None, False))  #338 (line in Coconut source)
        if token is not None]  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexemes)  #325 (line in Coconut source)


if TYPE_CHECKING:  #344 (line in Coconut source)
    _Joining = _coconut.TypeAliasType("_Joining", '(_coconut.typing.Tuple[_coconut.typing.Sequence[CommentAnnotation], _coconut.typing.Optional[(_coconut.typing.Union[Token, str])], T.Any, bool])')  # type: _coconut.typing.TypeAlias  #344 (line in Coconut source)
else:  #344 (line in Coconut source)
    _Joining = _coconut_type_alias('_Joining', '(_coconut.typing.Tuple[_coconut.typing.Sequence[CommentAnnotation], _coconut.typing.Optional[(_coconut.typing.Union[Token, str])], T.Any, bool])', _coconut.globals())  #344 (line in Coconut source)



if TYPE_CHECKING:  #347 (line in Coconut source)
    def _joined(state: _Joining, item: (_coconut.typing.Tuple[_coconut.typing.Union[Token, str], bool])) -> _Joining:  #347 (line in Coconut source)
        """What's before the next token, a token if there is one now, and its type."""  #347 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #347 (line in Coconut source)
            if _coconut.isinstance(state, _coconut.tuple) and _coconut.len(state) == 4:  #347 (line in Coconut source)
                if _coconut.isinstance(item, _coconut.tuple) and _coconut.len(item) == 2:  #347 (line in Coconut source)
                    pass  #347 (line in Coconut source)
                else:  #347 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(item, item if not _coconut.isinstance(item, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #347 (line in Coconut source)
            else:  #347 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(state, state if not _coconut.isinstance(state, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #347 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, CommentToken, 'CommentToken', 3)  # type: _coconut_matched_fields  #350 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, WsToken, 'WsToken', 3)  # type: _coconut_matched_fields  #353 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, WsToken, 'WsToken', 3)  # type: _coconut_matched_fields  #358 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #350 (line in Coconut source)
        _coconut_case_item_10 = state  #350 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((item,)))  #350 (line in Coconut source)
        _coconut_case_item_11 = item  #350 (line in Coconut source)
        if _coconut.bool():  #350 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #350 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 4  #350 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence)  #350 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 2  #350 (line in Coconut source)
            _coconut_case_item_12 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #350 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, CommentToken)  #350 (line in Coconut source)
            _coconut_case_before_0 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #350 (line in Coconut source)
            _coconut_case_last_0 = _coconut_case_item_10[2]  # pyright: ignore[reportGeneralTypeIssues]  #350 (line in Coconut source)
            _coconut_case_position_0 = _coconut.data_fields_tuple(_coconut.fields_of(CommentToken)(_coconut_case_item_12))[0]  #350 (line in Coconut source)
            _coconut_case_text_0 = _coconut.data_fields_tuple(_coconut.fields_of(CommentToken)(_coconut_case_item_12))[1]  #350 (line in Coconut source)
            return ((*_coconut_case_before_0, CommentA(_coconut_case_position_0, _coconut_case_text_0)), None, _coconut_case_last_0, False)  #351 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #353 (line in Coconut source)
        _coconut_case_item_13 = state  #353 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((item,)))  #353 (line in Coconut source)
        _coconut_case_item_14 = item  #353 (line in Coconut source)
        if _coconut.bool():  #353 (line in Coconut source)
            _coconut_case_position_1 = _coconut_case_text_1 = _coconut_sentinel  #353 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #353 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 4  #353 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence)  #353 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) == 2  #353 (line in Coconut source)
            _coconut_case_item_15 = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #353 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, WsToken)  #355 (line in Coconut source)
            _coconut_case_before_1 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #353 (line in Coconut source)
            _coconut_case_last_1 = _coconut_case_item_13[2]  # pyright: ignore[reportGeneralTypeIssues]  #353 (line in Coconut source)
            if "\n" in _coconut_case_text_1 and _coconut_case_last_1 in (BreakToken, ContinueToken, ReturnToken):  #356 (line in Coconut source)
                return ((*_coconut_case_before_1, WhiteSpace(_coconut_case_position_1, _coconut_case_text_1)), AutoSemiToken(_coconut_case_position_1, _coconut_case_text_1, ()), None, False)  #357 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #358 (line in Coconut source)
        _coconut_case_item_16 = state  #358 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((item,)))  #358 (line in Coconut source)
        _coconut_case_item_17 = item  #358 (line in Coconut source)
        if _coconut.bool():  #358 (line in Coconut source)
            _coconut_case_last_2 = _coconut_case_position_2 = _coconut_case_text_2 = _coconut_sentinel  #358 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #358 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 4  #358 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #358 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 2  #358 (line in Coconut source)
            _coconut_case_item_18 = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #358 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18, WsToken)  #358 (line in Coconut source)
            _coconut_case_before_2 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #358 (line in Coconut source)
            return ((*_coconut_case_before_2, WhiteSpace(_coconut_case_position_2, _coconut_case_text_2)), None, _coconut_case_last_2, False)  #359 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #361 (line in Coconut source)
        _coconut_case_item_19 = state  #361 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((item,)))  #361 (line in Coconut source)
        _coconut_case_item_20 = item  #361 (line in Coconut source)
        if _coconut.bool():  #361 (line in Coconut source)
            token = _coconut_sentinel  #361 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_19, (_coconut.str, _coconut.bytes))  #361 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_19) == 4  #361 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, _coconut.abc.Sequence)  #361 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_20) == 2  #361 (line in Coconut source)
            _coconut_case_before_3 = _coconut_case_item_19[0]  # pyright: ignore[reportGeneralTypeIssues]  #361 (line in Coconut source)
            _coconut_case_last_3 = _coconut_case_item_19[2]  # pyright: ignore[reportGeneralTypeIssues]  #361 (line in Coconut source)
            objects = _coconut_case_item_20[1]  # pyright: ignore[reportGeneralTypeIssues]  #361 (line in Coconut source)
            return ((), token if (isinstance)(token, str) else T.cast(T.Any, token)._replace(  #363 (line in Coconut source)
                    tokenComment=[*_coconut_case_before_3,]),  #364 (line in Coconut source)
                None if _coconut_case_last_3 is DotToken else type(token),  #366 (line in Coconut source)
                objects)  #367 (line in Coconut source)


        raise _coconut.NotImplementedError  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    @_coconut_match_params('2 state, item', {"state": '_Joining', "item": '(_coconut.typing.Tuple[_coconut.typing.Union[Token, str], bool])', "return": '_Joining'})  #347 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)
        """What's before the next token, a token if there is one now, and its type."""  #347 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        if not TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_sentinel  #347 (line in Coconut source)
        if not _coconut_match_check_3:  #350 (line in Coconut source)
            if not TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #350 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_case_fact_1 == 4 else -1  #350 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #350 (line in Coconut source)
                if _coconut_match_args_len == 2:  #350 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #350 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #350 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 4) and ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 2):  #350 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_31[0]  #350 (line in Coconut source)
                        _coconut_match_set_name_last = _coconut_match_temp_31[2]  #350 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32[0]  #350 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_33, CommentToken if TYPE_CHECKING or _coconut_type(CommentToken) is _coconut_type else _coconut_checkable(CommentToken)):  #350 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, CommentToken, 'CommentToken', 3)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                            if _coconut_match_temp_34 is not None:  #350 (line in Coconut source)
                                _coconut_match_set_name_position = _coconut_match_temp_34[0]  #350 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_34[1]  #350 (line in Coconut source)
                                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                                    _coconut_match_check_3 = True  #350 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #350 (line in Coconut source)
                                _coconut_match_check_3 = None  #350 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_33, CommentToken, 'CommentToken', 3, ())  #350 (line in Coconut source)
                if _coconut_match_check_3:  #350 (line in Coconut source)
                    before = _coconut_match_set_name_before  #350 (line in Coconut source)
                    last = _coconut_match_set_name_last  #350 (line in Coconut source)
                    position = _coconut_match_set_name_position  #350 (line in Coconut source)
                    text = _coconut_match_set_name_text  #350 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #350 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((before, _, last, _), (CommentToken(position, text, _), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #350 (line in Coconut source)

                    return ((*before, CommentA(position, text)), None, last, False)  #351 (line in Coconut source)

        if not _coconut_match_check_3:  #353 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #353 (line in Coconut source)
                if _coconut_match_args_len == 2:  #353 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #353 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #353 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 4) and ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2):  #353 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_35[0]  #353 (line in Coconut source)
                        _coconut_match_set_name_last = _coconut_match_temp_35[2]  #353 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36[0]  #353 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_37, WsToken if TYPE_CHECKING or _coconut_type(WsToken) is _coconut_type else _coconut_checkable(WsToken)):  #353 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_37, WsToken, 'WsToken', 3)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #353 (line in Coconut source)
                                _coconut_match_set_name_position = _coconut_match_temp_30[0]  #353 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_30[1]  #353 (line in Coconut source)
                                if not _coconut_match_kwargs:  #353 (line in Coconut source)
                                    _coconut_match_check_3 = True  #353 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #353 (line in Coconut source)
                                _coconut_match_check_3 = None  #353 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_37, WsToken, 'WsToken', 3, ())  #353 (line in Coconut source)
                if _coconut_match_check_3:  #353 (line in Coconut source)
                    before = _coconut_match_set_name_before  #353 (line in Coconut source)
                    last = _coconut_match_set_name_last  #353 (line in Coconut source)
                    position = _coconut_match_set_name_position  #353 (line in Coconut source)
                    text = _coconut_match_set_name_text  #353 (line in Coconut source)
                    if "\n" in text and last in (BreakToken, ContinueToken, ReturnToken):  #356 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #353 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((before, _, last, _), (WsToken(position, text, _), _), if "\\n" in text and last in (BreakToken, ContinueToken, ReturnToken))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #353 (line in Coconut source)

                        return ((*before, WhiteSpace(position, text)), AutoSemiToken(position, text, ()), None, False)  #357 (line in Coconut source)
                    else:  #353 (line in Coconut source)
                        _coconut_match_check_3 = False  #353 (line in Coconut source)
                        if not TYPE_CHECKING:  #353 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #353 (line in Coconut source)
                            _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_case_fact_1 == 4 else -1  #353 (line in Coconut source)

        if not _coconut_match_check_3:  #358 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #358 (line in Coconut source)
                if _coconut_match_args_len == 2:  #358 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #358 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #358 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 4) and ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_39, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_39) == 2):  #358 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_38[0]  #358 (line in Coconut source)
                        _coconut_match_set_name_last = _coconut_match_temp_38[2]  #358 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #358 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_30 is _coconut_match_temp_40 or _coconut.isinstance(_coconut_match_temp_40, WsToken if TYPE_CHECKING or _coconut_type(WsToken) is _coconut_type else _coconut_checkable(WsToken))):  #358 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, WsToken, 'WsToken', 3) if TYPE_CHECKING or _coconut_match_temp_30 is not _coconut_match_temp_40 else _coconut_match_temp_40  # type: _coconut_matched_fields  #358 (line in Coconut source)
                            if _coconut_match_temp_41 is not None:  #358 (line in Coconut source)
                                _coconut_match_set_name_position = _coconut_match_temp_41[0]  #358 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_41[1]  #358 (line in Coconut source)
                                if not _coconut_match_kwargs:  #358 (line in Coconut source)
                                    _coconut_match_check_3 = True  #358 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #358 (line in Coconut source)
                                _coconut_match_check_3 = None  #358 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_40, WsToken, 'WsToken', 3, ())  #358 (line in Coconut source)
                if _coconut_match_check_3:  #358 (line in Coconut source)
                    before = _coconut_match_set_name_before  #358 (line in Coconut source)
                    last = _coconut_match_set_name_last  #358 (line in Coconut source)
                    position = _coconut_match_set_name_position  #358 (line in Coconut source)
                    text = _coconut_match_set_name_text  #358 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #358 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((before, _, last, _), (WsToken(position, text, _), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #358 (line in Coconut source)

                    return ((*before, WhiteSpace(position, text)), None, last, False)  #359 (line in Coconut source)

        if not _coconut_match_check_3:  #361 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #361 (line in Coconut source)
                if _coconut_match_args_len == 2:  #361 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #361 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1]  #361 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 4) and ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_43, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_43) == 2):  #361 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_42[0]  #361 (line in Coconut source)
                        _coconut_match_set_name_last = _coconut_match_temp_42[2]  #361 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_43[0]  #361 (line in Coconut source)
                        _coconut_match_set_name_objects = _coconut_match_temp_43[1]  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_3 = True  #361 (line in Coconut source)
                if _coconut_match_check_3:  #361 (line in Coconut source)
                    before = _coconut_match_set_name_before  #361 (line in Coconut source)
                    last = _coconut_match_set_name_last  #361 (line in Coconut source)
                    token = _coconut_match_set_name_token  #361 (line in Coconut source)
                    objects = _coconut_match_set_name_objects  #361 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #361 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((before, _, last, _), (token, objects))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #361 (line in Coconut source)

                    return ((), token if (isinstance)(token, str) else T.cast(T.Any, token)._replace(  #363 (line in Coconut source)
                            tokenComment=[*before,]),  #364 (line in Coconut source)
                        None if last is DotToken else type(token),  #366 (line in Coconut source)
                        objects)  #367 (line in Coconut source)



        if not _coconut_match_check_3:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #347 (line in Coconut source)




__all__ = [  #371 (line in Coconut source)
    "alexTestTokeniser",  #372 (line in Coconut source)
    "keywords",  #373 (line in Coconut source)
    "lexemes",  #374 (line in Coconut source)
    "symbols"]  #375 (line in Coconut source)
