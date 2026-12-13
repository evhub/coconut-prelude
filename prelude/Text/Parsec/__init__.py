#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x553d0b02

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from __init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Parsec: monadic parser combinators with good error messages (the
parsec package).

A Parsec parser commits to an alternative as soon as it consumes input:
p <|> q only tries q if p failed without consuming anything, and try_(p)
makes p backtrack. Errors say where parsing failed, what was found, and
what was expected, as in Haskell:

    from prelude.Text.Parsec import *
    from prelude import operator <|>
    from prelude import operator <*
    from prelude import operator <$>

    number = (int <$> many1(digit)) <?> "number"
    numbers = sepBy(number, char(",")) <* eof
    parse(numbers, "", "1,22,333") == Right([1, 22, 333])
    str(parse(numbers, "input", "1,x").x)
    # 'input' (line 1, column 3):
    # unexpected "x"
    # expecting number

Parsers are data (a small interpreter runs them), so parsing never
overflows the stack however long the input or deep the grammar. A
recursive grammar refers to itself through lazy, which defers building
a parser until it runs:

    expr = lazy(() => number <|> between(char("("), char(")"), expr))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
    _coconut_sys.path.insert(0, _coconut_file_dir)
    _coconut_pop_path = True
    _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
    if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #31 (line in Coconut source)

from prelude.base.classes import asTypeOf  #33 (line in Coconut source)
from prelude.base.types import Just  #34 (line in Coconut source)
from prelude.base.types import nothing  #34 (line in Coconut source)
from prelude.base.types import Left  #34 (line in Coconut source)
from prelude.base.types import Right  #34 (line in Coconut source)
from prelude.base.types import Either  #34 (line in Coconut source)
from prelude.base.show import show  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.io import putStrLn  #36 (line in Coconut source)
from prelude.Data.Char import isSpace  #37 (line in Coconut source)
from prelude.Data.Char import isUpper  #37 (line in Coconut source)
from prelude.Data.Char import isLower  #37 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #37 (line in Coconut source)
from prelude.Data.Char import isAlpha  #37 (line in Coconut source)
from prelude.Data.Char import isDigit  #37 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #37 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #37 (line in Coconut source)


# Positions:


class SourcePos(_coconut.typing.NamedTuple("SourcePos", [("sourceName", 'str'), ("sourceLine", 'int'), ("sourceColumn", 'int')])):  #43 (line in Coconut source)
    """
    data SourcePos
    -- a line and column (both from 1) in a named source
    """  #47 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('sourceName', 'sourceLine', 'sourceColumn')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)

    def __str__(self) -> str:  #49 (line in Coconut source)
        return ('"{_coconut_format_0}" '.format(_coconut_format_0=(self.sourceName)) if self.sourceName else "") + "(line {_coconut_format_0}, column {_coconut_format_1})".format(_coconut_format_0=(self.sourceLine), _coconut_format_1=(self.sourceColumn))  #50 (line in Coconut source)



def _position(name: str, inp: str, idx: int) -> SourcePos:  #53 (line in Coconut source)
    """The position of inp[idx]: tabs move to the next multiple of 8, plus 1, as in Parsec."""  #54 (line in Coconut source)
    _coconut_where_line_0 = inp.count("\n", 0, idx) + 1  #56 (line in Coconut source)
    _coconut_where_line_start_0 = inp.rfind("\n", 0, idx) + 1  #57 (line in Coconut source)


    return SourcePos(name, _coconut_where_line_0, reduce(_advance_column, inp[_coconut_where_line_start_0:idx], 1))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #54 (line in Coconut source)

def _advance_column(col: int, c: str) -> int:  #60 (line in Coconut source)
    return col + 8 - (col - 1) % 8 if c == "\t" else col + 1  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance_column)  #63 (line in Coconut source)

sourceName = ((lambda _coconut_obj: _coconut_obj.sourceName) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceName"))  #64 (line in Coconut source)
sourceLine = ((lambda _coconut_obj: _coconut_obj.sourceLine) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceLine"))  #65 (line in Coconut source)
sourceColumn = ((lambda _coconut_obj: _coconut_obj.sourceColumn) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceColumn"))  #66 (line in Coconut source)


# Errors:


class _coconut_case_data_Message(_coconut.case_data):  #72 (line in Coconut source)
    """
    data Message = SysUnExpect String | UnExpect String | Expect String | Message String
    -- (Message is Msg here, since a case can't share its type's name)
    """  #76 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
_coconut_case_data_Message.__name__ = _coconut_case_data_Message.__qualname__ = _coconut_py_str('Message')  #72 (line in Coconut source)
class SysUnExpect(_coconut.typing.NamedTuple("SysUnExpect", [("msg", 'str')]), _coconut_case_data_Message, _coconut.case_data_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('msg',)  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)

class UnExpect(_coconut.typing.NamedTuple("UnExpect", [("msg", 'str')]), _coconut_case_data_Message, _coconut.case_data_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('msg',)  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)

class Expect(_coconut.typing.NamedTuple("Expect", [("msg", 'str')]), _coconut_case_data_Message, _coconut.case_data_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('msg',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)

class Msg(_coconut.typing.NamedTuple("Msg", [("msg", 'str')]), _coconut_case_data_Message, _coconut.case_data_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('msg',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)



if TYPE_CHECKING:  #72 (line in Coconut source)
    Message = SysUnExpect | UnExpect | Expect | Msg  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    Message = _coconut_case_data_Message  #72 (line in Coconut source)

def messageString(m: Message) -> str:  #83 (line in Coconut source)
    """
    messageString :: Message -> String
    """  #86 (line in Coconut source)
    return m.msg  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageString)  #89 (line in Coconut source)

_message_order: T.Dict[type, int] = {SysUnExpect: 0, UnExpect: 1, Expect: 2, Msg: 3}  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


class _Err(_coconut.typing.NamedTuple("_Err", [("index", 'int'), ("messages", 'T.Tuple[Message, ...]')])):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('index', 'messages')  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)



@_coconut_tco  #96 (line in Coconut source)
def _unknown(idx: int) -> _Err:  #96 (line in Coconut source)
    return _coconut_tail_call(_Err, idx, ())  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #98 (line in Coconut source)

def _merge(e1: _Err, e2: _Err) -> _Err:  #99 (line in Coconut source)
    return (e1 if e1.messages and not e2.messages else e2 if e2.messages and not e1.messages else _Err(e1.index, e1.messages + e2.messages) if e1.index == e2.index else e1 if e1.index > e2.index else e2)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #107 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def _set_expect(err: _Err, labels: T.Tuple[str, ...]) -> _Err:  #108 (line in Coconut source)
# setExpectErrors: replace err's Expect messages with labels
    return _coconut_tail_call(_Err, err.index, tuple((m for m in err.messages if not (isinstance)(m, Expect))) + (tuple((Expect(l) for l in labels)) or (Expect(""),)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_expect)  #117 (line in Coconut source)

class ParseError(_coconut.typing.NamedTuple("ParseError", [("errorPos", 'SourcePos'), ("messages", 'T.Tuple[Message, ...]')])):  #118 (line in Coconut source)
    """
    data ParseError
    -- where parsing failed (errorPos) and why (errorMessages); str(err)
    --  gives Parsec's message
    """  #123 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('errorPos', 'messages')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)

    def __str__(self) -> str:  #124 (line in Coconut source)
        return str(self.errorPos) + ":" + showErrorMessages(self.messages)  #124 (line in Coconut source)



errorPos = ((lambda _coconut_obj: _coconut_obj.errorPos) if TYPE_CHECKING else _coconut.operator.attrgetter("errorPos"))  #127 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def errorMessages(err: ParseError) -> T.List[Message]:  #130 (line in Coconut source)
    """
    errorMessages :: ParseError -> [Message]
    -- sorted by kind, as Parsec does
    """  #134 (line in Coconut source)
    return _coconut_tail_call(sorted, err.messages, key=lambda m: _message_order[type(m)])  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMessages)  #137 (line in Coconut source)

def errorIsUnknown(err: ParseError) -> bool:  #138 (line in Coconut source)
    """
    errorIsUnknown :: ParseError -> Bool
    """  #141 (line in Coconut source)
    return not err.messages  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorIsUnknown)  #144 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def _clean(strs: T.Iterable[str]) -> T.List[str]:  #145 (line in Coconut source)
# nub . filter (not . null)
    return _coconut_tail_call(list, dict.fromkeys((s for s in strs if s)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean)  #149 (line in Coconut source)

def _commas_or(ms: T.List[str]) -> str:  #150 (line in Coconut source)
    return ("" if not ms else ms[0] if len(ms) == 1 else ", ".join(ms[:-1]) + " or " + ms[-1])  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commas_or)  #156 (line in Coconut source)

def _show_many(pre: str, msgs: T.Sequence[Message]) -> str:  #157 (line in Coconut source)
    _coconut_where_ms_0 = _clean((m.msg for m in msgs))  #159 (line in Coconut source)


    return "" if not _coconut_where_ms_0 else _commas_or(_coconut_where_ms_0) if not pre else pre + " " + _commas_or(_coconut_where_ms_0)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_many)  #157 (line in Coconut source)

def showErrorMessages(msgs: T.Iterable[Message]) -> str:  #162 (line in Coconut source)
    """
    showErrorMessages :: ... -> [Message] -> String
    -- Parsec's English rendering of error messages
    """  #166 (line in Coconut source)
    _coconut_where_ordered_0 = sorted(msgs, key=lambda m: _message_order[type(m)])  #171 (line in Coconut source)
    _coconut_where_sys_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, SysUnExpect)]  #172 (line in Coconut source)
    _coconut_where_unexpect_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, UnExpect)]  #173 (line in Coconut source)
    _coconut_where_expect_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, Expect)]  #174 (line in Coconut source)
    _coconut_where_other_0 = [m for m in _coconut_where_ordered_0 if (isinstance)(m, Msg)]  #175 (line in Coconut source)
    _coconut_where_show_sys_0 = "" if _coconut_where_unexpect_0 or not _coconut_where_sys_0 else "unexpected " + (_coconut_where_sys_0[0].msg or "end of input")  #176 (line in Coconut source)


# Parsers:


    return ((_coconut.operator.add)("\n", "\n".join(_clean((_coconut_where_show_sys_0, _show_many("unexpected", _coconut_where_unexpect_0), _show_many("expecting", _coconut_where_expect_0), _show_many("", _coconut_where_other_0))))) if _coconut_where_ordered_0 else "unknown parse error")  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorMessages)  #166 (line in Coconut source)

class _coconut_case_data__Reply(_coconut.case_data):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
_coconut_case_data__Reply.__name__ = _coconut_case_data__Reply.__qualname__ = _coconut_py_str('_Reply')  #182 (line in Coconut source)
class _Ok(_coconut.typing.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("user", 'T.Any'), ("err", '_Err')]), _coconut_case_data__Reply, _coconut.case_data_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('value', 'index', 'user', 'err')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #183 (line in Coconut source)

class _Error(_coconut.typing.NamedTuple("_Error", [("err", '_Err'), ("consumed", 'bool')]), _coconut_case_data__Reply, _coconut.case_data_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('err', 'consumed')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #184 (line in Coconut source)



if TYPE_CHECKING:  #182 (line in Coconut source)
    _Reply = _Ok | _Error  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    _Reply = _coconut_case_data__Reply  #182 (line in Coconut source)

class _Ctx(_coconut.typing.NamedTuple("_Ctx", [("inp", 'str'), ("name", 'str')])):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('inp', 'name')  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #187 (line in Coconut source)



class _coconut_case_data_Parsec(_coconut.case_data):  #190 (line in Coconut source)
    """
    data Parsec s u a
    -- a parser of strs with user state; a Functor, Applicative, Monad,
    --  MonadFail, and Alternative (where <|> is Parsec's committed choice)
    """  #195 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)

    @staticmethod  #206 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #207 (line in Coconut source)
        return _coconut_tail_call(_Pure, x)  #207 (line in Coconut source)



    @staticmethod  #209 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #210 (line in Coconut source)
        return _coconut_tail_call(parserFail, msg)  #210 (line in Coconut source)



    @staticmethod  #212 (line in Coconut source)
    def __empty__() -> Parsec:  #213 (line in Coconut source)
        return parserZero  #213 (line in Coconut source)



    @_coconut_tco  #215 (line in Coconut source)
    def __fmap__(self, func: T.Callable[[T.Any,], T.Any]) -> Parsec:  #215 (line in Coconut source)
        return _coconut_tail_call(_Bind, _this(self), _coconut_base_compose(func, (_Pure, 0, False)))  #216 (line in Coconut source)



    @_coconut_tco  #218 (line in Coconut source)
    def __ap__(self, other: T.Any) -> Parsec:  #218 (line in Coconut source)
        return _coconut_tail_call(_Bind, _this(self), lambda f: asParsec(other).__fmap__(f))  #219 (line in Coconut source)



    @_coconut_tco  #221 (line in Coconut source)
    def __bind__(self, func: T.Callable[[T.Any,], T.Any]) -> Parsec:  #221 (line in Coconut source)
        return _coconut_tail_call(_Bind, _this(self), func)  #222 (line in Coconut source)



    @_coconut_tco  #224 (line in Coconut source)
    def __alt__(self, other: T.Any) -> Parsec:  #224 (line in Coconut source)
        return _coconut_tail_call(_Alt, _this(self), asParsec(other))  #225 (line in Coconut source)


#: Parser a = Parsec String () a

_coconut_case_data_Parsec.__name__ = _coconut_case_data_Parsec.__qualname__ = _coconut_py_str('Parsec')  #190 (line in Coconut source)
class _Prim(_coconut.typing.NamedTuple("_Prim", [("run", 'T.Callable[[_Ctx, int, T.Any], _Reply]')]), _coconut_case_data_Parsec, _coconut.case_data_variant):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ('run',)  #196 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #196 (line in Coconut source)

class _Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut_case_data_Parsec, _coconut.case_data_variant):  #197 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ('x',)  #197 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #197 (line in Coconut source)

class _Lazy(_coconut.typing.NamedTuple("_Lazy", [("thunk", 'T.Callable[[], T.Any]')]), _coconut_case_data_Parsec, _coconut.case_data_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('thunk',)  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #198 (line in Coconut source)

class _Bind(_coconut.typing.NamedTuple("_Bind", [("p", 'Parsec'), ("func", 'T.Callable[[T.Any,], T.Any]')]), _coconut_case_data_Parsec, _coconut.case_data_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('p', 'func')  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #199 (line in Coconut source)

class _Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut_case_data_Parsec, _coconut.case_data_variant):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('left', 'right')  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #200 (line in Coconut source)

class _Try(_coconut.typing.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut_case_data_Parsec, _coconut.case_data_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('inner',)  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #201 (line in Coconut source)

class _Label(_coconut.typing.NamedTuple("_Label", [("labelled", 'Parsec'), ("labels", 'T.Tuple[str, ...]')]), _coconut_case_data_Parsec, _coconut.case_data_variant):  #202 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ('labelled', 'labels')  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #202 (line in Coconut source)

class _LookAhead(_coconut.typing.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut_case_data_Parsec, _coconut.case_data_variant):  #203 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('ahead',)  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #203 (line in Coconut source)

class _Many(_coconut.typing.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut_case_data_Parsec, _coconut.case_data_variant):  #204 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('repeated',)  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #204 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    Parsec = _Prim | _Pure | _Lazy | _Bind | _Alt | _Try | _Label | _LookAhead | _Many  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    Parsec = _coconut_case_data_Parsec  #190 (line in Coconut source)

Parser = Parsec  #229 (line in Coconut source)

#: GenParser tok st a = Parsec [tok] st a
GenParser = Parsec  #232 (line in Coconut source)


def _this(self: T.Any) -> Parsec:  #235 (line in Coconut source)
# pyright types a case data method's self as its private base class
    return self  #237 (line in Coconut source)


#: parserZero :: Parsec s u a

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_this)  #: -- always fails, without consuming input or saying why (empty, mzero)  #241 (line in Coconut source)

parserZero: Parsec = _Prim(lambda ctx, idx, user: _Error(_unknown(idx), False))  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def asParsec(p: T.Any) -> Parsec:  #245 (line in Coconut source)
    """
    asParsec :: Parsec s u a -> Parsec s u a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #249 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), p, parserZero)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #252 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def lazy(thunk: T.Callable[[], T.Any]) -> Parsec:  #253 (line in Coconut source)
    """
    lazy :: (() -> Parsec s u a) -> Parsec s u a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #258 (line in Coconut source)
    return _coconut_tail_call(_Lazy, thunk)  #259 (line in Coconut source)


# The interpreter: _parse(node, ctx, idx, user, stack) runs node at idx,
# pushing a frame for each combinator it descends into; _reply pops the
# frames off again, each one turning its child's reply into its own. They
# call each other in tail position, so Coconut's TCO runs them as a loop,
# and the stack is a linked list of (frame, rest) pairs.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #268 (line in Coconut source)

class _coconut_case_data__Frame(_coconut.case_data):  #269 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
_coconut_case_data__Frame.__name__ = _coconut_case_data__Frame.__qualname__ = _coconut_py_str('_Frame')  #269 (line in Coconut source)
class _BindK(_coconut.typing.NamedTuple("_BindK", [("func", 'T.Callable[[T.Any,], T.Any]'), ("start", 'int')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #270 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('func', 'start')  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #270 (line in Coconut source)

class _ThenK(_coconut.typing.NamedTuple("_ThenK", [("start", 'int'), ("mid", 'int'), ("err", '_Err')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('start', 'mid', 'err')  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #271 (line in Coconut source)

class _AltK(_coconut.typing.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("user", 'T.Any')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ('right', 'start', 'user')  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #272 (line in Coconut source)

class _OrElseK(_coconut.typing.NamedTuple("_OrElseK", [("start", 'int'), ("err", '_Err')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #273 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ('start', 'err')  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #273 (line in Coconut source)

class _TryK(_coconut.collections.namedtuple("_TryK", ()), _coconut_case_data__Frame, _coconut.case_data_variant):  #274 (line in Coconut source)
    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ()  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #274 (line in Coconut source)

class _LabelK(_coconut.typing.NamedTuple("_LabelK", [("labels", 'T.Tuple[str, ...]'), ("start", 'int')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #275 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ('labels', 'start')  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #275 (line in Coconut source)

class _LookAheadK(_coconut.typing.NamedTuple("_LookAheadK", [("start", 'int'), ("user", 'T.Any')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #276 (line in Coconut source)
    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ('start', 'user')  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #276 (line in Coconut source)

class _ManyK(_coconut.typing.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Tuple[T.Any, ...]'), ("start", 'int'), ("user", 'T.Any')]), _coconut_case_data__Frame, _coconut.case_data_variant):  #277 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'user')  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #277 (line in Coconut source)



if TYPE_CHECKING:  #269 (line in Coconut source)
    _Frame = _BindK | _ThenK | _AltK | _OrElseK | _TryK | _LabelK | _LookAheadK | _ManyK  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    _Frame = _coconut_case_data__Frame  #269 (line in Coconut source)

_Stack = T.Tuple[T.Any, ...]  #280 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _parse(node: Parsec, ctx: _Ctx, idx: int, user: T.Any, stack: _Stack) -> _Reply:  #283 (line in Coconut source)
    _coconut_case_match_to_0 = node  #284 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #285 (line in Coconut source)
    if TYPE_CHECKING:  #285 (line in Coconut source)
        run = _coconut_sentinel  #285 (line in Coconut source)
    _coconut_match_temp_1 = _Prim  #285 (line in Coconut source)
    _coconut_match_temp_0 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #285 (line in Coconut source)
    _coconut_case_match_check_0 = True  #285 (line in Coconut source)
    if _coconut_case_match_check_0:  #285 (line in Coconut source)
        _coconut_case_match_check_0 = False  #285 (line in Coconut source)
        if not _coconut_case_match_check_0:  #285 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #285 (line in Coconut source)
            if (_coconut_match_temp_0) and (_coconut.isinstance(_coconut_case_match_to_0, _Prim)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #285 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_case_match_to_0[0]  #285 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #285 (line in Coconut source)
                if _coconut_match_temp_2:  #285 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #285 (line in Coconut source)
            if _coconut_case_match_check_0:  #285 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #285 (line in Coconut source)
                    run = _coconut_match_set_name_run  #285 (line in Coconut source)

        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #285 (line in Coconut source)
            if (not _coconut_match_temp_0) and (_coconut.isinstance(_coconut_case_match_to_0, _Prim)):  #285 (line in Coconut source)
                _coconut_case_match_check_0 = True  #285 (line in Coconut source)
            if _coconut_case_match_check_0:  #285 (line in Coconut source)
                _coconut_case_match_check_0 = False  #285 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #285 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_sentinel  #285 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #285 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_case_match_to_0  #285 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #285 (line in Coconut source)
                    if _coconut_case_match_check_0:  #285 (line in Coconut source)
                        if _coconut_match_set_name_run is not _coconut_sentinel:  #285 (line in Coconut source)
                            run = _coconut_match_set_name_run  #285 (line in Coconut source)

                if not _coconut_case_match_check_0:  #285 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_sentinel  #285 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #285 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.getattr(_Prim, '__match_args__', ())  # type: _coconut.typing.Any  #285 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #285 (line in Coconut source)
                            raise _coconut.TypeError("_Prim.__match_args__ must be a tuple")  #285 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) < 1:  #285 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Prim' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #285 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_3[0], _coconut_sentinel)  #285 (line in Coconut source)
                        if _coconut_match_temp_4 is not _coconut_sentinel:  #285 (line in Coconut source)
                            _coconut_match_set_name_run = _coconut_match_temp_4  #285 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #285 (line in Coconut source)
                    if _coconut_case_match_check_0:  #285 (line in Coconut source)
                        if _coconut_match_set_name_run is not _coconut_sentinel:  #285 (line in Coconut source)
                            run = _coconut_match_set_name_run  #285 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #285 (line in Coconut source)
        return _coconut_tail_call(_reply, run(ctx, idx, user), ctx, stack)  #286 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #287 (line in Coconut source)
        if TYPE_CHECKING:  #287 (line in Coconut source)
            x = _coconut_sentinel  #287 (line in Coconut source)
        _coconut_match_temp_6 = _Pure  #287 (line in Coconut source)
        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_temp_6, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_6)  #287 (line in Coconut source)
        _coconut_case_match_check_0 = True  #287 (line in Coconut source)
        if _coconut_case_match_check_0:  #287 (line in Coconut source)
            _coconut_case_match_check_0 = False  #287 (line in Coconut source)
            if not _coconut_case_match_check_0:  #287 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #287 (line in Coconut source)
                if (_coconut_match_temp_5) and (_coconut.isinstance(_coconut_case_match_to_0, _Pure)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #287 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #287 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #287 (line in Coconut source)
                    if _coconut_match_temp_7:  #287 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #287 (line in Coconut source)
                if _coconut_case_match_check_0:  #287 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #287 (line in Coconut source)
                        x = _coconut_match_set_name_x  #287 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #287 (line in Coconut source)
                if (not _coconut_match_temp_5) and (_coconut.isinstance(_coconut_case_match_to_0, _Pure)):  #287 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #287 (line in Coconut source)
                if _coconut_case_match_check_0:  #287 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #287 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #287 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #287 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #287 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_0  #287 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #287 (line in Coconut source)
                        if _coconut_case_match_check_0:  #287 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #287 (line in Coconut source)
                                x = _coconut_match_set_name_x  #287 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #287 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #287 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #287 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.getattr(_Pure, '__match_args__', ())  # type: _coconut.typing.Any  #287 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple):  #287 (line in Coconut source)
                                raise _coconut.TypeError("_Pure.__match_args__ must be a tuple")  #287 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_8) < 1:  #287 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #287 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_8[0], _coconut_sentinel)  #287 (line in Coconut source)
                            if _coconut_match_temp_9 is not _coconut_sentinel:  #287 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_9  #287 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #287 (line in Coconut source)
                        if _coconut_case_match_check_0:  #287 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #287 (line in Coconut source)
                                x = _coconut_match_set_name_x  #287 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #287 (line in Coconut source)
            return _coconut_tail_call(_reply, _Ok(x, idx, user, _unknown(idx)), ctx, stack)  #288 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #289 (line in Coconut source)
        if TYPE_CHECKING:  #289 (line in Coconut source)
            thunk = _coconut_sentinel  #289 (line in Coconut source)
        _coconut_match_temp_11 = _Lazy  #289 (line in Coconut source)
        _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #289 (line in Coconut source)
        _coconut_case_match_check_0 = True  #289 (line in Coconut source)
        if _coconut_case_match_check_0:  #289 (line in Coconut source)
            _coconut_case_match_check_0 = False  #289 (line in Coconut source)
            if not _coconut_case_match_check_0:  #289 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_sentinel  #289 (line in Coconut source)
                if (_coconut_match_temp_10) and (_coconut.isinstance(_coconut_case_match_to_0, _Lazy)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #289 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_case_match_to_0[0]  #289 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #289 (line in Coconut source)
                    if _coconut_match_temp_12:  #289 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #289 (line in Coconut source)
                if _coconut_case_match_check_0:  #289 (line in Coconut source)
                    if _coconut_match_set_name_thunk is not _coconut_sentinel:  #289 (line in Coconut source)
                        thunk = _coconut_match_set_name_thunk  #289 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #289 (line in Coconut source)
                if (not _coconut_match_temp_10) and (_coconut.isinstance(_coconut_case_match_to_0, _Lazy)):  #289 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #289 (line in Coconut source)
                if _coconut_case_match_check_0:  #289 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #289 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #289 (line in Coconut source)
                        _coconut_match_set_name_thunk = _coconut_sentinel  #289 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #289 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_case_match_to_0  #289 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #289 (line in Coconut source)
                        if _coconut_case_match_check_0:  #289 (line in Coconut source)
                            if _coconut_match_set_name_thunk is not _coconut_sentinel:  #289 (line in Coconut source)
                                thunk = _coconut_match_set_name_thunk  #289 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #289 (line in Coconut source)
                        _coconut_match_set_name_thunk = _coconut_sentinel  #289 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #289 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(_Lazy, '__match_args__', ())  # type: _coconut.typing.Any  #289 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #289 (line in Coconut source)
                                raise _coconut.TypeError("_Lazy.__match_args__ must be a tuple")  #289 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_13) < 1:  #289 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Lazy' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #289 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_13[0], _coconut_sentinel)  #289 (line in Coconut source)
                            if _coconut_match_temp_14 is not _coconut_sentinel:  #289 (line in Coconut source)
                                _coconut_match_set_name_thunk = _coconut_match_temp_14  #289 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #289 (line in Coconut source)
                        if _coconut_case_match_check_0:  #289 (line in Coconut source)
                            if _coconut_match_set_name_thunk is not _coconut_sentinel:  #289 (line in Coconut source)
                                thunk = _coconut_match_set_name_thunk  #289 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #289 (line in Coconut source)
            return _coconut_tail_call(_parse, asParsec(thunk()), ctx, idx, user, stack)  #290 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            p = _coconut_sentinel  #291 (line in Coconut source)
            func = _coconut_sentinel  #291 (line in Coconut source)
        _coconut_match_temp_16 = _Bind  #291 (line in Coconut source)
        _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_16, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_16)  #291 (line in Coconut source)
        _coconut_case_match_check_0 = True  #291 (line in Coconut source)
        if _coconut_case_match_check_0:  #291 (line in Coconut source)
            _coconut_case_match_check_0 = False  #291 (line in Coconut source)
            if not _coconut_case_match_check_0:  #291 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #291 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #291 (line in Coconut source)
                if (_coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_0, _Bind)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #291 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_case_match_to_0[0]  #291 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_case_match_to_0[1]  #291 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #291 (line in Coconut source)
                    if _coconut_match_temp_17:  #291 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #291 (line in Coconut source)
                if _coconut_case_match_check_0:  #291 (line in Coconut source)
                    if _coconut_match_set_name_p is not _coconut_sentinel:  #291 (line in Coconut source)
                        p = _coconut_match_set_name_p  #291 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #291 (line in Coconut source)
                        func = _coconut_match_set_name_func  #291 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #291 (line in Coconut source)
                if (not _coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_0, _Bind)):  #291 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #291 (line in Coconut source)
                if _coconut_case_match_check_0:  #291 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #291 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #291 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #291 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports 1)")  #291 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #291 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #291 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_sentinel  #291 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_sentinel  #291 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #291 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut.getattr(_Bind, '__match_args__', ())  # type: _coconut.typing.Any  #291 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_18, _coconut.tuple):  #291 (line in Coconut source)
                                raise _coconut.TypeError("_Bind.__match_args__ must be a tuple")  #291 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_18) < 2:  #291 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_18),))  #291 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_18[0], _coconut_sentinel)  #291 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_18[1], _coconut_sentinel)  #291 (line in Coconut source)
                            if (_coconut_match_temp_19 is not _coconut_sentinel) and (_coconut_match_temp_20 is not _coconut_sentinel):  #291 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_19  #291 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_20  #291 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #291 (line in Coconut source)
                        if _coconut_case_match_check_0:  #291 (line in Coconut source)
                            if _coconut_match_set_name_p is not _coconut_sentinel:  #291 (line in Coconut source)
                                p = _coconut_match_set_name_p  #291 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #291 (line in Coconut source)
                                func = _coconut_match_set_name_func  #291 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #291 (line in Coconut source)
            return _coconut_tail_call(_parse, p, ctx, idx, user, (_BindK(func, idx), stack))  #292 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #293 (line in Coconut source)
        if TYPE_CHECKING:  #293 (line in Coconut source)
            left = _coconut_sentinel  #293 (line in Coconut source)
            right = _coconut_sentinel  #293 (line in Coconut source)
        _coconut_match_temp_22 = _Alt  #293 (line in Coconut source)
        _coconut_match_temp_21 = _coconut.getattr(_coconut_match_temp_22, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_22)  #293 (line in Coconut source)
        _coconut_case_match_check_0 = True  #293 (line in Coconut source)
        if _coconut_case_match_check_0:  #293 (line in Coconut source)
            _coconut_case_match_check_0 = False  #293 (line in Coconut source)
            if not _coconut_case_match_check_0:  #293 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #293 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #293 (line in Coconut source)
                if (_coconut_match_temp_21) and (_coconut.isinstance(_coconut_case_match_to_0, _Alt)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #293 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_case_match_to_0[0]  #293 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_case_match_to_0[1]  #293 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #293 (line in Coconut source)
                    if _coconut_match_temp_23:  #293 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #293 (line in Coconut source)
                if _coconut_case_match_check_0:  #293 (line in Coconut source)
                    if _coconut_match_set_name_left is not _coconut_sentinel:  #293 (line in Coconut source)
                        left = _coconut_match_set_name_left  #293 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #293 (line in Coconut source)
                        right = _coconut_match_set_name_right  #293 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #293 (line in Coconut source)
                if (not _coconut_match_temp_21) and (_coconut.isinstance(_coconut_case_match_to_0, _Alt)):  #293 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #293 (line in Coconut source)
                if _coconut_case_match_check_0:  #293 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #293 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #293 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #293 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports 1)")  #293 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #293 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #293 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #293 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #293 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #293 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut.getattr(_Alt, '__match_args__', ())  # type: _coconut.typing.Any  #293 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_24, _coconut.tuple):  #293 (line in Coconut source)
                                raise _coconut.TypeError("_Alt.__match_args__ must be a tuple")  #293 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_24) < 2:  #293 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports %s)" % (_coconut.len(_coconut_match_temp_24),))  #293 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_24[0], _coconut_sentinel)  #293 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_24[1], _coconut_sentinel)  #293 (line in Coconut source)
                            if (_coconut_match_temp_25 is not _coconut_sentinel) and (_coconut_match_temp_26 is not _coconut_sentinel):  #293 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_25  #293 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_26  #293 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #293 (line in Coconut source)
                        if _coconut_case_match_check_0:  #293 (line in Coconut source)
                            if _coconut_match_set_name_left is not _coconut_sentinel:  #293 (line in Coconut source)
                                left = _coconut_match_set_name_left  #293 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #293 (line in Coconut source)
                                right = _coconut_match_set_name_right  #293 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #293 (line in Coconut source)
            return _coconut_tail_call(_parse, left, ctx, idx, user, (_AltK(right, idx, user), stack))  #294 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            inner = _coconut_sentinel  #295 (line in Coconut source)
        _coconut_match_temp_28 = _Try  #295 (line in Coconut source)
        _coconut_match_temp_27 = _coconut.getattr(_coconut_match_temp_28, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_28)  #295 (line in Coconut source)
        _coconut_case_match_check_0 = True  #295 (line in Coconut source)
        if _coconut_case_match_check_0:  #295 (line in Coconut source)
            _coconut_case_match_check_0 = False  #295 (line in Coconut source)
            if not _coconut_case_match_check_0:  #295 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #295 (line in Coconut source)
                if (_coconut_match_temp_27) and (_coconut.isinstance(_coconut_case_match_to_0, _Try)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #295 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_case_match_to_0[0]  #295 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #295 (line in Coconut source)
                    if _coconut_match_temp_29:  #295 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #295 (line in Coconut source)
                if _coconut_case_match_check_0:  #295 (line in Coconut source)
                    if _coconut_match_set_name_inner is not _coconut_sentinel:  #295 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #295 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #295 (line in Coconut source)
                if (not _coconut_match_temp_27) and (_coconut.isinstance(_coconut_case_match_to_0, _Try)):  #295 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #295 (line in Coconut source)
                if _coconut_case_match_check_0:  #295 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #295 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #295 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #295 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #295 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_case_match_to_0  #295 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #295 (line in Coconut source)
                        if _coconut_case_match_check_0:  #295 (line in Coconut source)
                            if _coconut_match_set_name_inner is not _coconut_sentinel:  #295 (line in Coconut source)
                                inner = _coconut_match_set_name_inner  #295 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #295 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #295 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #295 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut.getattr(_Try, '__match_args__', ())  # type: _coconut.typing.Any  #295 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_30, _coconut.tuple):  #295 (line in Coconut source)
                                raise _coconut.TypeError("_Try.__match_args__ must be a tuple")  #295 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_30) < 1:  #295 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Try' only supports %s)" % (_coconut.len(_coconut_match_temp_30),))  #295 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_30[0], _coconut_sentinel)  #295 (line in Coconut source)
                            if _coconut_match_temp_31 is not _coconut_sentinel:  #295 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_31  #295 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #295 (line in Coconut source)
                        if _coconut_case_match_check_0:  #295 (line in Coconut source)
                            if _coconut_match_set_name_inner is not _coconut_sentinel:  #295 (line in Coconut source)
                                inner = _coconut_match_set_name_inner  #295 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #295 (line in Coconut source)
            return _coconut_tail_call(_parse, inner, ctx, idx, user, (_TryK(), stack))  #296 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #297 (line in Coconut source)
        if TYPE_CHECKING:  #297 (line in Coconut source)
            labelled = _coconut_sentinel  #297 (line in Coconut source)
            labels = _coconut_sentinel  #297 (line in Coconut source)
        _coconut_match_temp_33 = _Label  #297 (line in Coconut source)
        _coconut_match_temp_32 = _coconut.getattr(_coconut_match_temp_33, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_33)  #297 (line in Coconut source)
        _coconut_case_match_check_0 = True  #297 (line in Coconut source)
        if _coconut_case_match_check_0:  #297 (line in Coconut source)
            _coconut_case_match_check_0 = False  #297 (line in Coconut source)
            if not _coconut_case_match_check_0:  #297 (line in Coconut source)
                _coconut_match_set_name_labelled = _coconut_sentinel  #297 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #297 (line in Coconut source)
                if (_coconut_match_temp_32) and (_coconut.isinstance(_coconut_case_match_to_0, _Label)) and (_coconut.len(_coconut_case_match_to_0) >= 2):  #297 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_case_match_to_0[0]  #297 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_case_match_to_0[1]  #297 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 2  #297 (line in Coconut source)
                    if _coconut_match_temp_34:  #297 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #297 (line in Coconut source)
                if _coconut_case_match_check_0:  #297 (line in Coconut source)
                    if _coconut_match_set_name_labelled is not _coconut_sentinel:  #297 (line in Coconut source)
                        labelled = _coconut_match_set_name_labelled  #297 (line in Coconut source)
                    if _coconut_match_set_name_labels is not _coconut_sentinel:  #297 (line in Coconut source)
                        labels = _coconut_match_set_name_labels  #297 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #297 (line in Coconut source)
                if (not _coconut_match_temp_32) and (_coconut.isinstance(_coconut_case_match_to_0, _Label)):  #297 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #297 (line in Coconut source)
                if _coconut_case_match_check_0:  #297 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #297 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #297 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #297 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Label' only supports 1)")  #297 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #297 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #297 (line in Coconut source)
                        _coconut_match_set_name_labelled = _coconut_sentinel  #297 (line in Coconut source)
                        _coconut_match_set_name_labels = _coconut_sentinel  #297 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #297 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut.getattr(_Label, '__match_args__', ())  # type: _coconut.typing.Any  #297 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_35, _coconut.tuple):  #297 (line in Coconut source)
                                raise _coconut.TypeError("_Label.__match_args__ must be a tuple")  #297 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_35) < 2:  #297 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Label' only supports %s)" % (_coconut.len(_coconut_match_temp_35),))  #297 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_35[0], _coconut_sentinel)  #297 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_35[1], _coconut_sentinel)  #297 (line in Coconut source)
                            if (_coconut_match_temp_36 is not _coconut_sentinel) and (_coconut_match_temp_37 is not _coconut_sentinel):  #297 (line in Coconut source)
                                _coconut_match_set_name_labelled = _coconut_match_temp_36  #297 (line in Coconut source)
                                _coconut_match_set_name_labels = _coconut_match_temp_37  #297 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #297 (line in Coconut source)
                        if _coconut_case_match_check_0:  #297 (line in Coconut source)
                            if _coconut_match_set_name_labelled is not _coconut_sentinel:  #297 (line in Coconut source)
                                labelled = _coconut_match_set_name_labelled  #297 (line in Coconut source)
                            if _coconut_match_set_name_labels is not _coconut_sentinel:  #297 (line in Coconut source)
                                labels = _coconut_match_set_name_labels  #297 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #297 (line in Coconut source)
            return _coconut_tail_call(_parse, labelled, ctx, idx, user, (_LabelK(labels, idx), stack))  #298 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            ahead = _coconut_sentinel  #299 (line in Coconut source)
        _coconut_match_temp_39 = _LookAhead  #299 (line in Coconut source)
        _coconut_match_temp_38 = _coconut.getattr(_coconut_match_temp_39, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_39)  #299 (line in Coconut source)
        _coconut_case_match_check_0 = True  #299 (line in Coconut source)
        if _coconut_case_match_check_0:  #299 (line in Coconut source)
            _coconut_case_match_check_0 = False  #299 (line in Coconut source)
            if not _coconut_case_match_check_0:  #299 (line in Coconut source)
                _coconut_match_set_name_ahead = _coconut_sentinel  #299 (line in Coconut source)
                if (_coconut_match_temp_38) and (_coconut.isinstance(_coconut_case_match_to_0, _LookAhead)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #299 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_case_match_to_0[0]  #299 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #299 (line in Coconut source)
                    if _coconut_match_temp_40:  #299 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #299 (line in Coconut source)
                if _coconut_case_match_check_0:  #299 (line in Coconut source)
                    if _coconut_match_set_name_ahead is not _coconut_sentinel:  #299 (line in Coconut source)
                        ahead = _coconut_match_set_name_ahead  #299 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #299 (line in Coconut source)
                if (not _coconut_match_temp_38) and (_coconut.isinstance(_coconut_case_match_to_0, _LookAhead)):  #299 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #299 (line in Coconut source)
                if _coconut_case_match_check_0:  #299 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #299 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #299 (line in Coconut source)
                        _coconut_match_set_name_ahead = _coconut_sentinel  #299 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #299 (line in Coconut source)
                            _coconut_match_set_name_ahead = _coconut_case_match_to_0  #299 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #299 (line in Coconut source)
                        if _coconut_case_match_check_0:  #299 (line in Coconut source)
                            if _coconut_match_set_name_ahead is not _coconut_sentinel:  #299 (line in Coconut source)
                                ahead = _coconut_match_set_name_ahead  #299 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #299 (line in Coconut source)
                        _coconut_match_set_name_ahead = _coconut_sentinel  #299 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #299 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut.getattr(_LookAhead, '__match_args__', ())  # type: _coconut.typing.Any  #299 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_41, _coconut.tuple):  #299 (line in Coconut source)
                                raise _coconut.TypeError("_LookAhead.__match_args__ must be a tuple")  #299 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_41) < 1:  #299 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_LookAhead' only supports %s)" % (_coconut.len(_coconut_match_temp_41),))  #299 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_41[0], _coconut_sentinel)  #299 (line in Coconut source)
                            if _coconut_match_temp_42 is not _coconut_sentinel:  #299 (line in Coconut source)
                                _coconut_match_set_name_ahead = _coconut_match_temp_42  #299 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #299 (line in Coconut source)
                        if _coconut_case_match_check_0:  #299 (line in Coconut source)
                            if _coconut_match_set_name_ahead is not _coconut_sentinel:  #299 (line in Coconut source)
                                ahead = _coconut_match_set_name_ahead  #299 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #299 (line in Coconut source)
            return _coconut_tail_call(_parse, ahead, ctx, idx, user, (_LookAheadK(idx, user), stack))  #300 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #301 (line in Coconut source)
        if TYPE_CHECKING:  #301 (line in Coconut source)
            repeated = _coconut_sentinel  #301 (line in Coconut source)
        _coconut_match_temp_44 = _Many  #301 (line in Coconut source)
        _coconut_match_temp_43 = _coconut.getattr(_coconut_match_temp_44, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_44)  #301 (line in Coconut source)
        _coconut_case_match_check_0 = True  #301 (line in Coconut source)
        if _coconut_case_match_check_0:  #301 (line in Coconut source)
            _coconut_case_match_check_0 = False  #301 (line in Coconut source)
            if not _coconut_case_match_check_0:  #301 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #301 (line in Coconut source)
                if (_coconut_match_temp_43) and (_coconut.isinstance(_coconut_case_match_to_0, _Many)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #301 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_case_match_to_0[0]  #301 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #301 (line in Coconut source)
                    if _coconut_match_temp_45:  #301 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #301 (line in Coconut source)
                if _coconut_case_match_check_0:  #301 (line in Coconut source)
                    if _coconut_match_set_name_repeated is not _coconut_sentinel:  #301 (line in Coconut source)
                        repeated = _coconut_match_set_name_repeated  #301 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #301 (line in Coconut source)
                if (not _coconut_match_temp_43) and (_coconut.isinstance(_coconut_case_match_to_0, _Many)):  #301 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #301 (line in Coconut source)
                if _coconut_case_match_check_0:  #301 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #301 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #301 (line in Coconut source)
                        _coconut_match_set_name_repeated = _coconut_sentinel  #301 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #301 (line in Coconut source)
                            _coconut_match_set_name_repeated = _coconut_case_match_to_0  #301 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #301 (line in Coconut source)
                        if _coconut_case_match_check_0:  #301 (line in Coconut source)
                            if _coconut_match_set_name_repeated is not _coconut_sentinel:  #301 (line in Coconut source)
                                repeated = _coconut_match_set_name_repeated  #301 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #301 (line in Coconut source)
                        _coconut_match_set_name_repeated = _coconut_sentinel  #301 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #301 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut.getattr(_Many, '__match_args__', ())  # type: _coconut.typing.Any  #301 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_46, _coconut.tuple):  #301 (line in Coconut source)
                                raise _coconut.TypeError("_Many.__match_args__ must be a tuple")  #301 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_46) < 1:  #301 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Many' only supports %s)" % (_coconut.len(_coconut_match_temp_46),))  #301 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_46[0], _coconut_sentinel)  #301 (line in Coconut source)
                            if _coconut_match_temp_47 is not _coconut_sentinel:  #301 (line in Coconut source)
                                _coconut_match_set_name_repeated = _coconut_match_temp_47  #301 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #301 (line in Coconut source)
                        if _coconut_case_match_check_0:  #301 (line in Coconut source)
                            if _coconut_match_set_name_repeated is not _coconut_sentinel:  #301 (line in Coconut source)
                                repeated = _coconut_match_set_name_repeated  #301 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #301 (line in Coconut source)
            return _coconut_tail_call(_parse, repeated, ctx, idx, user, (_ManyK(repeated, (), idx, user), stack))  #302 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Prim):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Lazy):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Try):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Label):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _Many):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            else:  #284 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #284 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #284 (line in Coconut source)

    raise TypeError("not a parser: {_coconut_format_0!r}".format(_coconut_format_0=(node)))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #305 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def _reply(reply: _Reply, ctx: _Ctx, stack: _Stack) -> _Reply:  #306 (line in Coconut source)
    if not stack:  #307 (line in Coconut source)
        return reply  #308 (line in Coconut source)
    frame, above = stack  #309 (line in Coconut source)
    if (isinstance)(reply, _Ok):  #310 (line in Coconut source)
        return _coconut_tail_call(_on_ok, frame, reply, ctx, above)  #311 (line in Coconut source)
    return _coconut_tail_call(_on_error, frame, T.cast(_Error, reply), ctx, above)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reply)  #314 (line in Coconut source)

@_coconut_tco  #315 (line in Coconut source)
def _on_ok(frame: _Frame, ok: _Ok, ctx: _Ctx, above: _Stack) -> _Reply:  #315 (line in Coconut source)
    _coconut_case_match_to_1 = frame  #316 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #317 (line in Coconut source)
    if TYPE_CHECKING:  #317 (line in Coconut source)
        func = _coconut_sentinel  #317 (line in Coconut source)
        bind_start = _coconut_sentinel  #317 (line in Coconut source)
    _coconut_match_temp_49 = _BindK  #317 (line in Coconut source)
    _coconut_match_temp_48 = _coconut.getattr(_coconut_match_temp_49, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_49)  #317 (line in Coconut source)
    _coconut_case_match_check_1 = True  #317 (line in Coconut source)
    if _coconut_case_match_check_1:  #317 (line in Coconut source)
        _coconut_case_match_check_1 = False  #317 (line in Coconut source)
        if not _coconut_case_match_check_1:  #317 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #317 (line in Coconut source)
            _coconut_match_set_name_bind_start = _coconut_sentinel  #317 (line in Coconut source)
            if (_coconut_match_temp_48) and (_coconut.isinstance(_coconut_case_match_to_1, _BindK)) and (_coconut.len(_coconut_case_match_to_1) >= 2):  #317 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_case_match_to_1[0]  #317 (line in Coconut source)
                _coconut_match_set_name_bind_start = _coconut_case_match_to_1[1]  #317 (line in Coconut source)
                _coconut_match_temp_50 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 2  #317 (line in Coconut source)
                if _coconut_match_temp_50:  #317 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #317 (line in Coconut source)
            if _coconut_case_match_check_1:  #317 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #317 (line in Coconut source)
                    func = _coconut_match_set_name_func  #317 (line in Coconut source)
                if _coconut_match_set_name_bind_start is not _coconut_sentinel:  #317 (line in Coconut source)
                    bind_start = _coconut_match_set_name_bind_start  #317 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #317 (line in Coconut source)
            if (not _coconut_match_temp_48) and (_coconut.isinstance(_coconut_case_match_to_1, _BindK)):  #317 (line in Coconut source)
                _coconut_case_match_check_1 = True  #317 (line in Coconut source)
            if _coconut_case_match_check_1:  #317 (line in Coconut source)
                _coconut_case_match_check_1 = False  #317 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #317 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #317 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_BindK' only supports 1)")  #317 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #317 (line in Coconut source)

                if not _coconut_case_match_check_1:  #317 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #317 (line in Coconut source)
                    _coconut_match_set_name_bind_start = _coconut_sentinel  #317 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #317 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut.getattr(_BindK, '__match_args__', ())  # type: _coconut.typing.Any  #317 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_51, _coconut.tuple):  #317 (line in Coconut source)
                            raise _coconut.TypeError("_BindK.__match_args__ must be a tuple")  #317 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_51) < 2:  #317 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_BindK' only supports %s)" % (_coconut.len(_coconut_match_temp_51),))  #317 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_51[0], _coconut_sentinel)  #317 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_51[1], _coconut_sentinel)  #317 (line in Coconut source)
                        if (_coconut_match_temp_52 is not _coconut_sentinel) and (_coconut_match_temp_53 is not _coconut_sentinel):  #317 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_52  #317 (line in Coconut source)
                            _coconut_match_set_name_bind_start = _coconut_match_temp_53  #317 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #317 (line in Coconut source)
                    if _coconut_case_match_check_1:  #317 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #317 (line in Coconut source)
                            func = _coconut_match_set_name_func  #317 (line in Coconut source)
                        if _coconut_match_set_name_bind_start is not _coconut_sentinel:  #317 (line in Coconut source)
                            bind_start = _coconut_match_set_name_bind_start  #317 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #317 (line in Coconut source)
        return _coconut_tail_call(_parse, asParsec(func(ok.value)), ctx, ok.index, ok.user, (_ThenK(bind_start, ok.index, ok.err), above))  #318 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            mid = _coconut_sentinel  #321 (line in Coconut source)
            first_err = _coconut_sentinel  #321 (line in Coconut source)
        _coconut_match_temp_55 = _ThenK  #321 (line in Coconut source)
        _coconut_match_temp_54 = _coconut.getattr(_coconut_match_temp_55, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_55)  #321 (line in Coconut source)
        _coconut_case_match_check_1 = True  #321 (line in Coconut source)
        if _coconut_case_match_check_1:  #321 (line in Coconut source)
            _coconut_case_match_check_1 = False  #321 (line in Coconut source)
            if not _coconut_case_match_check_1:  #321 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_sentinel  #321 (line in Coconut source)
                _coconut_match_set_name_first_err = _coconut_sentinel  #321 (line in Coconut source)
                if (_coconut_match_temp_54) and (_coconut.isinstance(_coconut_case_match_to_1, _ThenK)) and (_coconut.len(_coconut_case_match_to_1) >= 3):  #321 (line in Coconut source)
                    _coconut_match_set_name_mid = _coconut_case_match_to_1[1]  #321 (line in Coconut source)
                    _coconut_match_set_name_first_err = _coconut_case_match_to_1[2]  #321 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(3, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(3, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 3  #321 (line in Coconut source)
                    if _coconut_match_temp_56:  #321 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #321 (line in Coconut source)
                if _coconut_case_match_check_1:  #321 (line in Coconut source)
                    if _coconut_match_set_name_mid is not _coconut_sentinel:  #321 (line in Coconut source)
                        mid = _coconut_match_set_name_mid  #321 (line in Coconut source)
                    if _coconut_match_set_name_first_err is not _coconut_sentinel:  #321 (line in Coconut source)
                        first_err = _coconut_match_set_name_first_err  #321 (line in Coconut source)
# an empty ok after p keeps p's error (for its "expecting"s)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #321 (line in Coconut source)
                if (not _coconut_match_temp_54) and (_coconut.isinstance(_coconut_case_match_to_1, _ThenK)):  #321 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #321 (line in Coconut source)
                if _coconut_case_match_check_1:  #321 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #321 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #321 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #321 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_ThenK' only supports 1)")  #321 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #321 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #321 (line in Coconut source)
                        _coconut_match_set_name_mid = _coconut_sentinel  #321 (line in Coconut source)
                        _coconut_match_set_name_first_err = _coconut_sentinel  #321 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #321 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut.getattr(_ThenK, '__match_args__', ())  # type: _coconut.typing.Any  #321 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_57, _coconut.tuple):  #321 (line in Coconut source)
                                raise _coconut.TypeError("_ThenK.__match_args__ must be a tuple")  #321 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_57) < 3:  #321 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_ThenK' only supports %s)" % (_coconut.len(_coconut_match_temp_57),))  #321 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_57[0], _coconut_sentinel)  #321 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_57[1], _coconut_sentinel)  #321 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_57[2], _coconut_sentinel)  #321 (line in Coconut source)
                            if (_coconut_match_temp_58 is not _coconut_sentinel) and (_coconut_match_temp_59 is not _coconut_sentinel) and (_coconut_match_temp_60 is not _coconut_sentinel):  #321 (line in Coconut source)
                                _coconut_match_set_name_mid = _coconut_match_temp_59  #321 (line in Coconut source)
                                _coconut_match_set_name_first_err = _coconut_match_temp_60  #321 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #321 (line in Coconut source)
                        if _coconut_case_match_check_1:  #321 (line in Coconut source)
                            if _coconut_match_set_name_mid is not _coconut_sentinel:  #321 (line in Coconut source)
                                mid = _coconut_match_set_name_mid  #321 (line in Coconut source)
                            if _coconut_match_set_name_first_err is not _coconut_sentinel:  #321 (line in Coconut source)
                                first_err = _coconut_match_set_name_first_err  #321 (line in Coconut source)




        if _coconut_case_match_check_1 and not (ok.index == mid):  #321 (line in Coconut source)
            _coconut_case_match_check_1 = False  #321 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #321 (line in Coconut source)
            return _coconut_tail_call(_reply, ok._replace(err=_merge(first_err, ok.err)), ctx, above)  #323 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #324 (line in Coconut source)
        if TYPE_CHECKING:  #324 (line in Coconut source)
            start = _coconut_sentinel  #324 (line in Coconut source)
            left_err = _coconut_sentinel  #324 (line in Coconut source)
        _coconut_match_temp_62 = _OrElseK  #324 (line in Coconut source)
        _coconut_match_temp_61 = _coconut.getattr(_coconut_match_temp_62, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_62)  #324 (line in Coconut source)
        _coconut_case_match_check_1 = True  #324 (line in Coconut source)
        if _coconut_case_match_check_1:  #324 (line in Coconut source)
            _coconut_case_match_check_1 = False  #324 (line in Coconut source)
            if not _coconut_case_match_check_1:  #324 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #324 (line in Coconut source)
                _coconut_match_set_name_left_err = _coconut_sentinel  #324 (line in Coconut source)
                if (_coconut_match_temp_61) and (_coconut.isinstance(_coconut_case_match_to_1, _OrElseK)) and (_coconut.len(_coconut_case_match_to_1) >= 2):  #324 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_case_match_to_1[0]  #324 (line in Coconut source)
                    _coconut_match_set_name_left_err = _coconut_case_match_to_1[1]  #324 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 2  #324 (line in Coconut source)
                    if _coconut_match_temp_63:  #324 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #324 (line in Coconut source)
                if _coconut_case_match_check_1:  #324 (line in Coconut source)
                    if _coconut_match_set_name_start is not _coconut_sentinel:  #324 (line in Coconut source)
                        start = _coconut_match_set_name_start  #324 (line in Coconut source)
                    if _coconut_match_set_name_left_err is not _coconut_sentinel:  #324 (line in Coconut source)
                        left_err = _coconut_match_set_name_left_err  #324 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #324 (line in Coconut source)
                if (not _coconut_match_temp_61) and (_coconut.isinstance(_coconut_case_match_to_1, _OrElseK)):  #324 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #324 (line in Coconut source)
                if _coconut_case_match_check_1:  #324 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #324 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #324 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #324 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_OrElseK' only supports 1)")  #324 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #324 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #324 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_sentinel  #324 (line in Coconut source)
                        _coconut_match_set_name_left_err = _coconut_sentinel  #324 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #324 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut.getattr(_OrElseK, '__match_args__', ())  # type: _coconut.typing.Any  #324 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_64, _coconut.tuple):  #324 (line in Coconut source)
                                raise _coconut.TypeError("_OrElseK.__match_args__ must be a tuple")  #324 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_64) < 2:  #324 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_OrElseK' only supports %s)" % (_coconut.len(_coconut_match_temp_64),))  #324 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_64[0], _coconut_sentinel)  #324 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_64[1], _coconut_sentinel)  #324 (line in Coconut source)
                            if (_coconut_match_temp_65 is not _coconut_sentinel) and (_coconut_match_temp_66 is not _coconut_sentinel):  #324 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_65  #324 (line in Coconut source)
                                _coconut_match_set_name_left_err = _coconut_match_temp_66  #324 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #324 (line in Coconut source)
                        if _coconut_case_match_check_1:  #324 (line in Coconut source)
                            if _coconut_match_set_name_start is not _coconut_sentinel:  #324 (line in Coconut source)
                                start = _coconut_match_set_name_start  #324 (line in Coconut source)
                            if _coconut_match_set_name_left_err is not _coconut_sentinel:  #324 (line in Coconut source)
                                left_err = _coconut_match_set_name_left_err  #324 (line in Coconut source)




        if _coconut_case_match_check_1 and not (ok.index == start):  #324 (line in Coconut source)
            _coconut_case_match_check_1 = False  #324 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #324 (line in Coconut source)
            return _coconut_tail_call(_reply, ok._replace(err=_merge(left_err, ok.err)), ctx, above)  #325 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #326 (line in Coconut source)
        if TYPE_CHECKING:  #326 (line in Coconut source)
            labels = _coconut_sentinel  #326 (line in Coconut source)
            label_start = _coconut_sentinel  #326 (line in Coconut source)
        _coconut_match_temp_68 = _LabelK  #326 (line in Coconut source)
        _coconut_match_temp_67 = _coconut.getattr(_coconut_match_temp_68, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_68)  #326 (line in Coconut source)
        _coconut_case_match_check_1 = True  #326 (line in Coconut source)
        if _coconut_case_match_check_1:  #326 (line in Coconut source)
            _coconut_case_match_check_1 = False  #326 (line in Coconut source)
            if not _coconut_case_match_check_1:  #326 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #326 (line in Coconut source)
                _coconut_match_set_name_label_start = _coconut_sentinel  #326 (line in Coconut source)
                if (_coconut_match_temp_67) and (_coconut.isinstance(_coconut_case_match_to_1, _LabelK)) and (_coconut.len(_coconut_case_match_to_1) >= 2):  #326 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_case_match_to_1[0]  #326 (line in Coconut source)
                    _coconut_match_set_name_label_start = _coconut_case_match_to_1[1]  #326 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 2  #326 (line in Coconut source)
                    if _coconut_match_temp_69:  #326 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #326 (line in Coconut source)
                if _coconut_case_match_check_1:  #326 (line in Coconut source)
                    if _coconut_match_set_name_labels is not _coconut_sentinel:  #326 (line in Coconut source)
                        labels = _coconut_match_set_name_labels  #326 (line in Coconut source)
                    if _coconut_match_set_name_label_start is not _coconut_sentinel:  #326 (line in Coconut source)
                        label_start = _coconut_match_set_name_label_start  #326 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #326 (line in Coconut source)
                if (not _coconut_match_temp_67) and (_coconut.isinstance(_coconut_case_match_to_1, _LabelK)):  #326 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #326 (line in Coconut source)
                if _coconut_case_match_check_1:  #326 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #326 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #326 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #326 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LabelK' only supports 1)")  #326 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #326 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #326 (line in Coconut source)
                        _coconut_match_set_name_labels = _coconut_sentinel  #326 (line in Coconut source)
                        _coconut_match_set_name_label_start = _coconut_sentinel  #326 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #326 (line in Coconut source)
                            _coconut_match_temp_70 = _coconut.getattr(_LabelK, '__match_args__', ())  # type: _coconut.typing.Any  #326 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_70, _coconut.tuple):  #326 (line in Coconut source)
                                raise _coconut.TypeError("_LabelK.__match_args__ must be a tuple")  #326 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_70) < 2:  #326 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LabelK' only supports %s)" % (_coconut.len(_coconut_match_temp_70),))  #326 (line in Coconut source)
                            _coconut_match_temp_71 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_70[0], _coconut_sentinel)  #326 (line in Coconut source)
                            _coconut_match_temp_72 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_70[1], _coconut_sentinel)  #326 (line in Coconut source)
                            if (_coconut_match_temp_71 is not _coconut_sentinel) and (_coconut_match_temp_72 is not _coconut_sentinel):  #326 (line in Coconut source)
                                _coconut_match_set_name_labels = _coconut_match_temp_71  #326 (line in Coconut source)
                                _coconut_match_set_name_label_start = _coconut_match_temp_72  #326 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #326 (line in Coconut source)
                        if _coconut_case_match_check_1:  #326 (line in Coconut source)
                            if _coconut_match_set_name_labels is not _coconut_sentinel:  #326 (line in Coconut source)
                                labels = _coconut_match_set_name_labels  #326 (line in Coconut source)
                            if _coconut_match_set_name_label_start is not _coconut_sentinel:  #326 (line in Coconut source)
                                label_start = _coconut_match_set_name_label_start  #326 (line in Coconut source)




        if _coconut_case_match_check_1 and not (ok.index == label_start and ok.err.messages):  #326 (line in Coconut source)
            _coconut_case_match_check_1 = False  #326 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #326 (line in Coconut source)
            return _coconut_tail_call(_reply, ok._replace(err=_set_expect(ok.err, labels)), ctx, above)  #327 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #328 (line in Coconut source)
        if TYPE_CHECKING:  #328 (line in Coconut source)
            ahead_start = _coconut_sentinel  #328 (line in Coconut source)
            ahead_user = _coconut_sentinel  #328 (line in Coconut source)
        _coconut_match_temp_74 = _LookAheadK  #328 (line in Coconut source)
        _coconut_match_temp_73 = _coconut.getattr(_coconut_match_temp_74, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_74)  #328 (line in Coconut source)
        _coconut_case_match_check_1 = True  #328 (line in Coconut source)
        if _coconut_case_match_check_1:  #328 (line in Coconut source)
            _coconut_case_match_check_1 = False  #328 (line in Coconut source)
            if not _coconut_case_match_check_1:  #328 (line in Coconut source)
                _coconut_match_set_name_ahead_start = _coconut_sentinel  #328 (line in Coconut source)
                _coconut_match_set_name_ahead_user = _coconut_sentinel  #328 (line in Coconut source)
                if (_coconut_match_temp_73) and (_coconut.isinstance(_coconut_case_match_to_1, _LookAheadK)) and (_coconut.len(_coconut_case_match_to_1) >= 2):  #328 (line in Coconut source)
                    _coconut_match_set_name_ahead_start = _coconut_case_match_to_1[0]  #328 (line in Coconut source)
                    _coconut_match_set_name_ahead_user = _coconut_case_match_to_1[1]  #328 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 2  #328 (line in Coconut source)
                    if _coconut_match_temp_75:  #328 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #328 (line in Coconut source)
                if _coconut_case_match_check_1:  #328 (line in Coconut source)
                    if _coconut_match_set_name_ahead_start is not _coconut_sentinel:  #328 (line in Coconut source)
                        ahead_start = _coconut_match_set_name_ahead_start  #328 (line in Coconut source)
                    if _coconut_match_set_name_ahead_user is not _coconut_sentinel:  #328 (line in Coconut source)
                        ahead_user = _coconut_match_set_name_ahead_user  #328 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #328 (line in Coconut source)
                if (not _coconut_match_temp_73) and (_coconut.isinstance(_coconut_case_match_to_1, _LookAheadK)):  #328 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #328 (line in Coconut source)
                if _coconut_case_match_check_1:  #328 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #328 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #328 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #328 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LookAheadK' only supports 1)")  #328 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #328 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #328 (line in Coconut source)
                        _coconut_match_set_name_ahead_start = _coconut_sentinel  #328 (line in Coconut source)
                        _coconut_match_set_name_ahead_user = _coconut_sentinel  #328 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #328 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut.getattr(_LookAheadK, '__match_args__', ())  # type: _coconut.typing.Any  #328 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_76, _coconut.tuple):  #328 (line in Coconut source)
                                raise _coconut.TypeError("_LookAheadK.__match_args__ must be a tuple")  #328 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_76) < 2:  #328 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LookAheadK' only supports %s)" % (_coconut.len(_coconut_match_temp_76),))  #328 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_76[0], _coconut_sentinel)  #328 (line in Coconut source)
                            _coconut_match_temp_78 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_76[1], _coconut_sentinel)  #328 (line in Coconut source)
                            if (_coconut_match_temp_77 is not _coconut_sentinel) and (_coconut_match_temp_78 is not _coconut_sentinel):  #328 (line in Coconut source)
                                _coconut_match_set_name_ahead_start = _coconut_match_temp_77  #328 (line in Coconut source)
                                _coconut_match_set_name_ahead_user = _coconut_match_temp_78  #328 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #328 (line in Coconut source)
                        if _coconut_case_match_check_1:  #328 (line in Coconut source)
                            if _coconut_match_set_name_ahead_start is not _coconut_sentinel:  #328 (line in Coconut source)
                                ahead_start = _coconut_match_set_name_ahead_start  #328 (line in Coconut source)
                            if _coconut_match_set_name_ahead_user is not _coconut_sentinel:  #328 (line in Coconut source)
                                ahead_user = _coconut_match_set_name_ahead_user  #328 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #328 (line in Coconut source)
            return _coconut_tail_call(_reply, _Ok(ok.value, ahead_start, ahead_user, _unknown(ahead_start)), ctx, above)  #329 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #330 (line in Coconut source)
        if TYPE_CHECKING:  #330 (line in Coconut source)
            repeated = _coconut_sentinel  #330 (line in Coconut source)
            items = _coconut_sentinel  #330 (line in Coconut source)
            iter_start = _coconut_sentinel  #330 (line in Coconut source)
        _coconut_match_temp_80 = _ManyK  #330 (line in Coconut source)
        _coconut_match_temp_79 = _coconut.getattr(_coconut_match_temp_80, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_80, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_80)  #330 (line in Coconut source)
        _coconut_case_match_check_1 = True  #330 (line in Coconut source)
        if _coconut_case_match_check_1:  #330 (line in Coconut source)
            _coconut_case_match_check_1 = False  #330 (line in Coconut source)
            if not _coconut_case_match_check_1:  #330 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #330 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #330 (line in Coconut source)
                _coconut_match_set_name_iter_start = _coconut_sentinel  #330 (line in Coconut source)
                if (_coconut_match_temp_79) and (_coconut.isinstance(_coconut_case_match_to_1, _ManyK)) and (_coconut.len(_coconut_case_match_to_1) >= 4):  #330 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_case_match_to_1[0]  #330 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_case_match_to_1[1]  #330 (line in Coconut source)
                    _coconut_match_set_name_iter_start = _coconut_case_match_to_1[2]  #330 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(4, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(4, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 4  #330 (line in Coconut source)
                    if _coconut_match_temp_81:  #330 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #330 (line in Coconut source)
                if _coconut_case_match_check_1:  #330 (line in Coconut source)
                    if _coconut_match_set_name_repeated is not _coconut_sentinel:  #330 (line in Coconut source)
                        repeated = _coconut_match_set_name_repeated  #330 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #330 (line in Coconut source)
                        items = _coconut_match_set_name_items  #330 (line in Coconut source)
                    if _coconut_match_set_name_iter_start is not _coconut_sentinel:  #330 (line in Coconut source)
                        iter_start = _coconut_match_set_name_iter_start  #330 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #330 (line in Coconut source)
                if (not _coconut_match_temp_79) and (_coconut.isinstance(_coconut_case_match_to_1, _ManyK)):  #330 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #330 (line in Coconut source)
                if _coconut_case_match_check_1:  #330 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #330 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #330 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #330 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_ManyK' only supports 1)")  #330 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #330 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #330 (line in Coconut source)
                        _coconut_match_set_name_repeated = _coconut_sentinel  #330 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #330 (line in Coconut source)
                        _coconut_match_set_name_iter_start = _coconut_sentinel  #330 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #330 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut.getattr(_ManyK, '__match_args__', ())  # type: _coconut.typing.Any  #330 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_82, _coconut.tuple):  #330 (line in Coconut source)
                                raise _coconut.TypeError("_ManyK.__match_args__ must be a tuple")  #330 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_82) < 4:  #330 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_ManyK' only supports %s)" % (_coconut.len(_coconut_match_temp_82),))  #330 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_82[0], _coconut_sentinel)  #330 (line in Coconut source)
                            _coconut_match_temp_84 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_82[1], _coconut_sentinel)  #330 (line in Coconut source)
                            _coconut_match_temp_85 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_82[2], _coconut_sentinel)  #330 (line in Coconut source)
                            _coconut_match_temp_86 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_82[3], _coconut_sentinel)  #330 (line in Coconut source)
                            if (_coconut_match_temp_83 is not _coconut_sentinel) and (_coconut_match_temp_84 is not _coconut_sentinel) and (_coconut_match_temp_85 is not _coconut_sentinel) and (_coconut_match_temp_86 is not _coconut_sentinel):  #330 (line in Coconut source)
                                _coconut_match_set_name_repeated = _coconut_match_temp_83  #330 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_84  #330 (line in Coconut source)
                                _coconut_match_set_name_iter_start = _coconut_match_temp_85  #330 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #330 (line in Coconut source)
                        if _coconut_case_match_check_1:  #330 (line in Coconut source)
                            if _coconut_match_set_name_repeated is not _coconut_sentinel:  #330 (line in Coconut source)
                                repeated = _coconut_match_set_name_repeated  #330 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #330 (line in Coconut source)
                                items = _coconut_match_set_name_items  #330 (line in Coconut source)
                            if _coconut_match_set_name_iter_start is not _coconut_sentinel:  #330 (line in Coconut source)
                                iter_start = _coconut_match_set_name_iter_start  #330 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #330 (line in Coconut source)
            if ok.index == iter_start:  #331 (line in Coconut source)
                raise ValueError("Text.ParserCombinators.Parsec.Prim.many: combinator 'many' is applied to a parser that accepts an empty string.")  #332 (line in Coconut source)
            return _coconut_tail_call(_parse, repeated, ctx, ok.index, ok.user, (_ManyK(repeated, (ok.value, items), ok.index, ok.user), above))  #335 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #338 (line in Coconut source)
        _coconut_case_match_check_1 = True  #338 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #338 (line in Coconut source)
            pass  #339 (line in Coconut source)
# the other frames pass a successful reply through unchanged
    if _coconut_case_match_check_1 is False:  #316 (line in Coconut source)
        if TYPE_CHECKING:  #316 (line in Coconut source)
            _coconut.match_already_handled()  #316 (line in Coconut source)

    return _coconut_tail_call(_reply, ok, ctx, above)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_ok)  #343 (line in Coconut source)

@_coconut_tco  #344 (line in Coconut source)
def _on_error(frame: _Frame, error: _Error, ctx: _Ctx, above: _Stack) -> _Reply:  #344 (line in Coconut source)
    if error.consumed:  #345 (line in Coconut source)
# only try_ catches an error after input was consumed
        return _coconut_tail_call(_reply, _Error(error.err, False) if (isinstance)(frame, _TryK) else error, ctx, above)  #347 (line in Coconut source)
    _coconut_case_match_to_2 = frame  #348 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #349 (line in Coconut source)
    if TYPE_CHECKING:  #349 (line in Coconut source)
        start = _coconut_sentinel  #349 (line in Coconut source)
        mid = _coconut_sentinel  #349 (line in Coconut source)
        then_err = _coconut_sentinel  #349 (line in Coconut source)
    _coconut_match_temp_88 = _ThenK  #349 (line in Coconut source)
    _coconut_match_temp_87 = _coconut.getattr(_coconut_match_temp_88, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_88)  #349 (line in Coconut source)
    _coconut_case_match_check_2 = True  #349 (line in Coconut source)
    if _coconut_case_match_check_2:  #349 (line in Coconut source)
        _coconut_case_match_check_2 = False  #349 (line in Coconut source)
        if not _coconut_case_match_check_2:  #349 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #349 (line in Coconut source)
            _coconut_match_set_name_mid = _coconut_sentinel  #349 (line in Coconut source)
            _coconut_match_set_name_then_err = _coconut_sentinel  #349 (line in Coconut source)
            if (_coconut_match_temp_87) and (_coconut.isinstance(_coconut_case_match_to_2, _ThenK)) and (_coconut.len(_coconut_case_match_to_2) >= 3):  #349 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_case_match_to_2[0]  #349 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_case_match_to_2[1]  #349 (line in Coconut source)
                _coconut_match_set_name_then_err = _coconut_case_match_to_2[2]  #349 (line in Coconut source)
                _coconut_match_temp_89 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(3, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(3, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 3  #349 (line in Coconut source)
                if _coconut_match_temp_89:  #349 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #349 (line in Coconut source)
            if _coconut_case_match_check_2:  #349 (line in Coconut source)
                if _coconut_match_set_name_start is not _coconut_sentinel:  #349 (line in Coconut source)
                    start = _coconut_match_set_name_start  #349 (line in Coconut source)
                if _coconut_match_set_name_mid is not _coconut_sentinel:  #349 (line in Coconut source)
                    mid = _coconut_match_set_name_mid  #349 (line in Coconut source)
                if _coconut_match_set_name_then_err is not _coconut_sentinel:  #349 (line in Coconut source)
                    then_err = _coconut_match_set_name_then_err  #349 (line in Coconut source)

        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #349 (line in Coconut source)
            if (not _coconut_match_temp_87) and (_coconut.isinstance(_coconut_case_match_to_2, _ThenK)):  #349 (line in Coconut source)
                _coconut_case_match_check_2 = True  #349 (line in Coconut source)
            if _coconut_case_match_check_2:  #349 (line in Coconut source)
                _coconut_case_match_check_2 = False  #349 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #349 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #349 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_ThenK' only supports 1)")  #349 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #349 (line in Coconut source)

                if not _coconut_case_match_check_2:  #349 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_sentinel  #349 (line in Coconut source)
                    _coconut_match_set_name_mid = _coconut_sentinel  #349 (line in Coconut source)
                    _coconut_match_set_name_then_err = _coconut_sentinel  #349 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #349 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut.getattr(_ThenK, '__match_args__', ())  # type: _coconut.typing.Any  #349 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_90, _coconut.tuple):  #349 (line in Coconut source)
                            raise _coconut.TypeError("_ThenK.__match_args__ must be a tuple")  #349 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_90) < 3:  #349 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_ThenK' only supports %s)" % (_coconut.len(_coconut_match_temp_90),))  #349 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_90[0], _coconut_sentinel)  #349 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_90[1], _coconut_sentinel)  #349 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_90[2], _coconut_sentinel)  #349 (line in Coconut source)
                        if (_coconut_match_temp_91 is not _coconut_sentinel) and (_coconut_match_temp_92 is not _coconut_sentinel) and (_coconut_match_temp_93 is not _coconut_sentinel):  #349 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_91  #349 (line in Coconut source)
                            _coconut_match_set_name_mid = _coconut_match_temp_92  #349 (line in Coconut source)
                            _coconut_match_set_name_then_err = _coconut_match_temp_93  #349 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #349 (line in Coconut source)
                    if _coconut_case_match_check_2:  #349 (line in Coconut source)
                        if _coconut_match_set_name_start is not _coconut_sentinel:  #349 (line in Coconut source)
                            start = _coconut_match_set_name_start  #349 (line in Coconut source)
                        if _coconut_match_set_name_mid is not _coconut_sentinel:  #349 (line in Coconut source)
                            mid = _coconut_match_set_name_mid  #349 (line in Coconut source)
                        if _coconut_match_set_name_then_err is not _coconut_sentinel:  #349 (line in Coconut source)
                            then_err = _coconut_match_set_name_then_err  #349 (line in Coconut source)




    if _coconut_case_match_check_2 is True:  #349 (line in Coconut source)
        return _coconut_tail_call(_reply, _Error(_merge(then_err, error.err), mid > start), ctx, above)  #350 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #351 (line in Coconut source)
        if TYPE_CHECKING:  #351 (line in Coconut source)
            right = _coconut_sentinel  #351 (line in Coconut source)
            alt_start = _coconut_sentinel  #351 (line in Coconut source)
            alt_user = _coconut_sentinel  #351 (line in Coconut source)
        _coconut_match_temp_95 = _AltK  #351 (line in Coconut source)
        _coconut_match_temp_94 = _coconut.getattr(_coconut_match_temp_95, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_95)  #351 (line in Coconut source)
        _coconut_case_match_check_2 = True  #351 (line in Coconut source)
        if _coconut_case_match_check_2:  #351 (line in Coconut source)
            _coconut_case_match_check_2 = False  #351 (line in Coconut source)
            if not _coconut_case_match_check_2:  #351 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_alt_start = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_alt_user = _coconut_sentinel  #351 (line in Coconut source)
                if (_coconut_match_temp_94) and (_coconut.isinstance(_coconut_case_match_to_2, _AltK)) and (_coconut.len(_coconut_case_match_to_2) >= 3):  #351 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_case_match_to_2[0]  #351 (line in Coconut source)
                    _coconut_match_set_name_alt_start = _coconut_case_match_to_2[1]  #351 (line in Coconut source)
                    _coconut_match_set_name_alt_user = _coconut_case_match_to_2[2]  #351 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(3, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(3, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 3  #351 (line in Coconut source)
                    if _coconut_match_temp_96:  #351 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #351 (line in Coconut source)
                if _coconut_case_match_check_2:  #351 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #351 (line in Coconut source)
                        right = _coconut_match_set_name_right  #351 (line in Coconut source)
                    if _coconut_match_set_name_alt_start is not _coconut_sentinel:  #351 (line in Coconut source)
                        alt_start = _coconut_match_set_name_alt_start  #351 (line in Coconut source)
                    if _coconut_match_set_name_alt_user is not _coconut_sentinel:  #351 (line in Coconut source)
                        alt_user = _coconut_match_set_name_alt_user  #351 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #351 (line in Coconut source)
                if (not _coconut_match_temp_94) and (_coconut.isinstance(_coconut_case_match_to_2, _AltK)):  #351 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #351 (line in Coconut source)
                if _coconut_case_match_check_2:  #351 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #351 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #351 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #351 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_AltK' only supports 1)")  #351 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #351 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #351 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #351 (line in Coconut source)
                        _coconut_match_set_name_alt_start = _coconut_sentinel  #351 (line in Coconut source)
                        _coconut_match_set_name_alt_user = _coconut_sentinel  #351 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #351 (line in Coconut source)
                            _coconut_match_temp_97 = _coconut.getattr(_AltK, '__match_args__', ())  # type: _coconut.typing.Any  #351 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_97, _coconut.tuple):  #351 (line in Coconut source)
                                raise _coconut.TypeError("_AltK.__match_args__ must be a tuple")  #351 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_97) < 3:  #351 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_AltK' only supports %s)" % (_coconut.len(_coconut_match_temp_97),))  #351 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_97[0], _coconut_sentinel)  #351 (line in Coconut source)
                            _coconut_match_temp_99 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_97[1], _coconut_sentinel)  #351 (line in Coconut source)
                            _coconut_match_temp_100 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_97[2], _coconut_sentinel)  #351 (line in Coconut source)
                            if (_coconut_match_temp_98 is not _coconut_sentinel) and (_coconut_match_temp_99 is not _coconut_sentinel) and (_coconut_match_temp_100 is not _coconut_sentinel):  #351 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_98  #351 (line in Coconut source)
                                _coconut_match_set_name_alt_start = _coconut_match_temp_99  #351 (line in Coconut source)
                                _coconut_match_set_name_alt_user = _coconut_match_temp_100  #351 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #351 (line in Coconut source)
                        if _coconut_case_match_check_2:  #351 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #351 (line in Coconut source)
                                right = _coconut_match_set_name_right  #351 (line in Coconut source)
                            if _coconut_match_set_name_alt_start is not _coconut_sentinel:  #351 (line in Coconut source)
                                alt_start = _coconut_match_set_name_alt_start  #351 (line in Coconut source)
                            if _coconut_match_set_name_alt_user is not _coconut_sentinel:  #351 (line in Coconut source)
                                alt_user = _coconut_match_set_name_alt_user  #351 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #351 (line in Coconut source)
            return _coconut_tail_call(_parse, right, ctx, alt_start, alt_user, (_OrElseK(alt_start, error.err), above))  #352 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #353 (line in Coconut source)
        if TYPE_CHECKING:  #353 (line in Coconut source)
            else_err = _coconut_sentinel  #353 (line in Coconut source)
        _coconut_match_temp_102 = _OrElseK  #353 (line in Coconut source)
        _coconut_match_temp_101 = _coconut.getattr(_coconut_match_temp_102, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_102, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_102)  #353 (line in Coconut source)
        _coconut_case_match_check_2 = True  #353 (line in Coconut source)
        if _coconut_case_match_check_2:  #353 (line in Coconut source)
            _coconut_case_match_check_2 = False  #353 (line in Coconut source)
            if not _coconut_case_match_check_2:  #353 (line in Coconut source)
                _coconut_match_set_name_else_err = _coconut_sentinel  #353 (line in Coconut source)
                if (_coconut_match_temp_101) and (_coconut.isinstance(_coconut_case_match_to_2, _OrElseK)) and (_coconut.len(_coconut_case_match_to_2) >= 2):  #353 (line in Coconut source)
                    _coconut_match_set_name_else_err = _coconut_case_match_to_2[1]  #353 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 2  #353 (line in Coconut source)
                    if _coconut_match_temp_103:  #353 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #353 (line in Coconut source)
                if _coconut_case_match_check_2:  #353 (line in Coconut source)
                    if _coconut_match_set_name_else_err is not _coconut_sentinel:  #353 (line in Coconut source)
                        else_err = _coconut_match_set_name_else_err  #353 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #353 (line in Coconut source)
                if (not _coconut_match_temp_101) and (_coconut.isinstance(_coconut_case_match_to_2, _OrElseK)):  #353 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #353 (line in Coconut source)
                if _coconut_case_match_check_2:  #353 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #353 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #353 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #353 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_OrElseK' only supports 1)")  #353 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #353 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #353 (line in Coconut source)
                        _coconut_match_set_name_else_err = _coconut_sentinel  #353 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #353 (line in Coconut source)
                            _coconut_match_temp_104 = _coconut.getattr(_OrElseK, '__match_args__', ())  # type: _coconut.typing.Any  #353 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_104, _coconut.tuple):  #353 (line in Coconut source)
                                raise _coconut.TypeError("_OrElseK.__match_args__ must be a tuple")  #353 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_104) < 2:  #353 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_OrElseK' only supports %s)" % (_coconut.len(_coconut_match_temp_104),))  #353 (line in Coconut source)
                            _coconut_match_temp_105 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_104[0], _coconut_sentinel)  #353 (line in Coconut source)
                            _coconut_match_temp_106 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_104[1], _coconut_sentinel)  #353 (line in Coconut source)
                            if (_coconut_match_temp_105 is not _coconut_sentinel) and (_coconut_match_temp_106 is not _coconut_sentinel):  #353 (line in Coconut source)
                                _coconut_match_set_name_else_err = _coconut_match_temp_106  #353 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #353 (line in Coconut source)
                        if _coconut_case_match_check_2:  #353 (line in Coconut source)
                            if _coconut_match_set_name_else_err is not _coconut_sentinel:  #353 (line in Coconut source)
                                else_err = _coconut_match_set_name_else_err  #353 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #353 (line in Coconut source)
            return _coconut_tail_call(_reply, _Error(_merge(else_err, error.err), False), ctx, above)  #354 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #355 (line in Coconut source)
        if TYPE_CHECKING:  #355 (line in Coconut source)
            labels = _coconut_sentinel  #355 (line in Coconut source)
        _coconut_match_temp_108 = _LabelK  #355 (line in Coconut source)
        _coconut_match_temp_107 = _coconut.getattr(_coconut_match_temp_108, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_108, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_108)  #355 (line in Coconut source)
        _coconut_case_match_check_2 = True  #355 (line in Coconut source)
        if _coconut_case_match_check_2:  #355 (line in Coconut source)
            _coconut_case_match_check_2 = False  #355 (line in Coconut source)
            if not _coconut_case_match_check_2:  #355 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #355 (line in Coconut source)
                if (_coconut_match_temp_107) and (_coconut.isinstance(_coconut_case_match_to_2, _LabelK)) and (_coconut.len(_coconut_case_match_to_2) >= 2):  #355 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_case_match_to_2[0]  #355 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 2  #355 (line in Coconut source)
                    if _coconut_match_temp_109:  #355 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #355 (line in Coconut source)
                if _coconut_case_match_check_2:  #355 (line in Coconut source)
                    if _coconut_match_set_name_labels is not _coconut_sentinel:  #355 (line in Coconut source)
                        labels = _coconut_match_set_name_labels  #355 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #355 (line in Coconut source)
                if (not _coconut_match_temp_107) and (_coconut.isinstance(_coconut_case_match_to_2, _LabelK)):  #355 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #355 (line in Coconut source)
                if _coconut_case_match_check_2:  #355 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #355 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #355 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #355 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LabelK' only supports 1)")  #355 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #355 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #355 (line in Coconut source)
                        _coconut_match_set_name_labels = _coconut_sentinel  #355 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #355 (line in Coconut source)
                            _coconut_match_temp_110 = _coconut.getattr(_LabelK, '__match_args__', ())  # type: _coconut.typing.Any  #355 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_110, _coconut.tuple):  #355 (line in Coconut source)
                                raise _coconut.TypeError("_LabelK.__match_args__ must be a tuple")  #355 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_110) < 2:  #355 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LabelK' only supports %s)" % (_coconut.len(_coconut_match_temp_110),))  #355 (line in Coconut source)
                            _coconut_match_temp_111 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_110[0], _coconut_sentinel)  #355 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_110[1], _coconut_sentinel)  #355 (line in Coconut source)
                            if (_coconut_match_temp_111 is not _coconut_sentinel) and (_coconut_match_temp_112 is not _coconut_sentinel):  #355 (line in Coconut source)
                                _coconut_match_set_name_labels = _coconut_match_temp_111  #355 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #355 (line in Coconut source)
                        if _coconut_case_match_check_2:  #355 (line in Coconut source)
                            if _coconut_match_set_name_labels is not _coconut_sentinel:  #355 (line in Coconut source)
                                labels = _coconut_match_set_name_labels  #355 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #355 (line in Coconut source)
            return _coconut_tail_call(_reply, _Error(_set_expect(error.err, labels), False), ctx, above)  #356 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            items = _coconut_sentinel  #357 (line in Coconut source)
            done_start = _coconut_sentinel  #357 (line in Coconut source)
            done_user = _coconut_sentinel  #357 (line in Coconut source)
        _coconut_match_temp_114 = _ManyK  #357 (line in Coconut source)
        _coconut_match_temp_113 = _coconut.getattr(_coconut_match_temp_114, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_114, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_114)  #357 (line in Coconut source)
        _coconut_case_match_check_2 = True  #357 (line in Coconut source)
        if _coconut_case_match_check_2:  #357 (line in Coconut source)
            _coconut_case_match_check_2 = False  #357 (line in Coconut source)
            if not _coconut_case_match_check_2:  #357 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #357 (line in Coconut source)
                _coconut_match_set_name_done_start = _coconut_sentinel  #357 (line in Coconut source)
                _coconut_match_set_name_done_user = _coconut_sentinel  #357 (line in Coconut source)
                if (_coconut_match_temp_113) and (_coconut.isinstance(_coconut_case_match_to_2, _ManyK)) and (_coconut.len(_coconut_case_match_to_2) >= 4):  #357 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_case_match_to_2[1]  #357 (line in Coconut source)
                    _coconut_match_set_name_done_start = _coconut_case_match_to_2[2]  #357 (line in Coconut source)
                    _coconut_match_set_name_done_user = _coconut_case_match_to_2[3]  #357 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(4, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(4, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 4  #357 (line in Coconut source)
                    if _coconut_match_temp_115:  #357 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #357 (line in Coconut source)
                if _coconut_case_match_check_2:  #357 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #357 (line in Coconut source)
                        items = _coconut_match_set_name_items  #357 (line in Coconut source)
                    if _coconut_match_set_name_done_start is not _coconut_sentinel:  #357 (line in Coconut source)
                        done_start = _coconut_match_set_name_done_start  #357 (line in Coconut source)
                    if _coconut_match_set_name_done_user is not _coconut_sentinel:  #357 (line in Coconut source)
                        done_user = _coconut_match_set_name_done_user  #357 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #357 (line in Coconut source)
                if (not _coconut_match_temp_113) and (_coconut.isinstance(_coconut_case_match_to_2, _ManyK)):  #357 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #357 (line in Coconut source)
                if _coconut_case_match_check_2:  #357 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #357 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #357 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #357 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_ManyK' only supports 1)")  #357 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #357 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #357 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #357 (line in Coconut source)
                        _coconut_match_set_name_done_start = _coconut_sentinel  #357 (line in Coconut source)
                        _coconut_match_set_name_done_user = _coconut_sentinel  #357 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #357 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut.getattr(_ManyK, '__match_args__', ())  # type: _coconut.typing.Any  #357 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_116, _coconut.tuple):  #357 (line in Coconut source)
                                raise _coconut.TypeError("_ManyK.__match_args__ must be a tuple")  #357 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_116) < 4:  #357 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_ManyK' only supports %s)" % (_coconut.len(_coconut_match_temp_116),))  #357 (line in Coconut source)
                            _coconut_match_temp_117 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_116[0], _coconut_sentinel)  #357 (line in Coconut source)
                            _coconut_match_temp_118 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_116[1], _coconut_sentinel)  #357 (line in Coconut source)
                            _coconut_match_temp_119 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_116[2], _coconut_sentinel)  #357 (line in Coconut source)
                            _coconut_match_temp_120 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_116[3], _coconut_sentinel)  #357 (line in Coconut source)
                            if (_coconut_match_temp_117 is not _coconut_sentinel) and (_coconut_match_temp_118 is not _coconut_sentinel) and (_coconut_match_temp_119 is not _coconut_sentinel) and (_coconut_match_temp_120 is not _coconut_sentinel):  #357 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_118  #357 (line in Coconut source)
                                _coconut_match_set_name_done_start = _coconut_match_temp_119  #357 (line in Coconut source)
                                _coconut_match_set_name_done_user = _coconut_match_temp_120  #357 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #357 (line in Coconut source)
                        if _coconut_case_match_check_2:  #357 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #357 (line in Coconut source)
                                items = _coconut_match_set_name_items  #357 (line in Coconut source)
                            if _coconut_match_set_name_done_start is not _coconut_sentinel:  #357 (line in Coconut source)
                                done_start = _coconut_match_set_name_done_start  #357 (line in Coconut source)
                            if _coconut_match_set_name_done_user is not _coconut_sentinel:  #357 (line in Coconut source)
                                done_user = _coconut_match_set_name_done_user  #357 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #357 (line in Coconut source)
            return _coconut_tail_call(_reply, _Ok(_unroll(items), done_start, done_user, error.err), ctx, above)  #358 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #359 (line in Coconut source)
        _coconut_case_match_check_2 = True  #359 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #359 (line in Coconut source)
            pass  #360 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #348 (line in Coconut source)
        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut.match_already_handled()  #348 (line in Coconut source)

    return _coconut_tail_call(_reply, error, ctx, above)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_error)  #363 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def _unroll(items: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #364 (line in Coconut source)
    """The list a cons list (x, (y, (z, ()))) built in reverse holds, in order."""  #365 (line in Coconut source)
    return _coconut_tail_call((list), (reversed)((list)((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, iterate(_coconut.operator.itemgetter((1)), items))))))  #366 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #378 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def runParser(p: T.Any, state: T.Any, name: str, inp: str) -> Either:  #379 (line in Coconut source)
    """
    runParser :: Parsec s u a -> u -> SourceName -> s -> Either ParseError a
    """  #382 (line in Coconut source)
    _coconut_case_match_to_3 = _parse(asParsec(p), _Ctx(inp, name), 0, state, ())  #383 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #384 (line in Coconut source)
    if TYPE_CHECKING:  #384 (line in Coconut source)
        x = _coconut_sentinel  #384 (line in Coconut source)
    _coconut_match_temp_122 = _Ok  #384 (line in Coconut source)
    _coconut_match_temp_121 = _coconut.getattr(_coconut_match_temp_122, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_122)  #384 (line in Coconut source)
    _coconut_case_match_check_3 = True  #384 (line in Coconut source)
    if _coconut_case_match_check_3:  #384 (line in Coconut source)
        _coconut_case_match_check_3 = False  #384 (line in Coconut source)
        if not _coconut_case_match_check_3:  #384 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #384 (line in Coconut source)
            if (_coconut_match_temp_121) and (_coconut.isinstance(_coconut_case_match_to_3, _Ok)) and (_coconut.len(_coconut_case_match_to_3) >= 4):  #384 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_3[0]  #384 (line in Coconut source)
                _coconut_match_temp_123 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(4, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(4, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 4  #384 (line in Coconut source)
                if _coconut_match_temp_123:  #384 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #384 (line in Coconut source)
            if _coconut_case_match_check_3:  #384 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #384 (line in Coconut source)
                    x = _coconut_match_set_name_x  #384 (line in Coconut source)

        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #384 (line in Coconut source)
            if (not _coconut_match_temp_121) and (_coconut.isinstance(_coconut_case_match_to_3, _Ok)):  #384 (line in Coconut source)
                _coconut_case_match_check_3 = True  #384 (line in Coconut source)
            if _coconut_case_match_check_3:  #384 (line in Coconut source)
                _coconut_case_match_check_3 = False  #384 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #384 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #384 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_Ok' only supports 1)")  #384 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #384 (line in Coconut source)

                if not _coconut_case_match_check_3:  #384 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #384 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #384 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut.getattr(_Ok, '__match_args__', ())  # type: _coconut.typing.Any  #384 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_124, _coconut.tuple):  #384 (line in Coconut source)
                            raise _coconut.TypeError("_Ok.__match_args__ must be a tuple")  #384 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_124) < 4:  #384 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_Ok' only supports %s)" % (_coconut.len(_coconut_match_temp_124),))  #384 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_124[0], _coconut_sentinel)  #384 (line in Coconut source)
                        _coconut_match_temp_126 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_124[1], _coconut_sentinel)  #384 (line in Coconut source)
                        _coconut_match_temp_127 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_124[2], _coconut_sentinel)  #384 (line in Coconut source)
                        _coconut_match_temp_128 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_124[3], _coconut_sentinel)  #384 (line in Coconut source)
                        if (_coconut_match_temp_125 is not _coconut_sentinel) and (_coconut_match_temp_126 is not _coconut_sentinel) and (_coconut_match_temp_127 is not _coconut_sentinel) and (_coconut_match_temp_128 is not _coconut_sentinel):  #384 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_125  #384 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #384 (line in Coconut source)
                    if _coconut_case_match_check_3:  #384 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #384 (line in Coconut source)
                            x = _coconut_match_set_name_x  #384 (line in Coconut source)




    if _coconut_case_match_check_3 is True:  #384 (line in Coconut source)
        return _coconut_tail_call(Right, x)  #385 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #386 (line in Coconut source)
        if TYPE_CHECKING:  #386 (line in Coconut source)
            err = _coconut_sentinel  #386 (line in Coconut source)
        _coconut_match_temp_130 = _Error  #386 (line in Coconut source)
        _coconut_match_temp_129 = _coconut.getattr(_coconut_match_temp_130, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_130, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_130)  #386 (line in Coconut source)
        _coconut_case_match_check_3 = True  #386 (line in Coconut source)
        if _coconut_case_match_check_3:  #386 (line in Coconut source)
            _coconut_case_match_check_3 = False  #386 (line in Coconut source)
            if not _coconut_case_match_check_3:  #386 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #386 (line in Coconut source)
                if (_coconut_match_temp_129) and (_coconut.isinstance(_coconut_case_match_to_3, _Error)) and (_coconut.len(_coconut_case_match_to_3) >= 2):  #386 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_case_match_to_3[0]  #386 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 2  #386 (line in Coconut source)
                    if _coconut_match_temp_131:  #386 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #386 (line in Coconut source)
                if _coconut_case_match_check_3:  #386 (line in Coconut source)
                    if _coconut_match_set_name_err is not _coconut_sentinel:  #386 (line in Coconut source)
                        err = _coconut_match_set_name_err  #386 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #386 (line in Coconut source)
                if (not _coconut_match_temp_129) and (_coconut.isinstance(_coconut_case_match_to_3, _Error)):  #386 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #386 (line in Coconut source)
                if _coconut_case_match_check_3:  #386 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #386 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #386 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #386 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Error' only supports 1)")  #386 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #386 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #386 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_sentinel  #386 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #386 (line in Coconut source)
                            _coconut_match_temp_132 = _coconut.getattr(_Error, '__match_args__', ())  # type: _coconut.typing.Any  #386 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_132, _coconut.tuple):  #386 (line in Coconut source)
                                raise _coconut.TypeError("_Error.__match_args__ must be a tuple")  #386 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_132) < 2:  #386 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Error' only supports %s)" % (_coconut.len(_coconut_match_temp_132),))  #386 (line in Coconut source)
                            _coconut_match_temp_133 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_132[0], _coconut_sentinel)  #386 (line in Coconut source)
                            _coconut_match_temp_134 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_132[1], _coconut_sentinel)  #386 (line in Coconut source)
                            if (_coconut_match_temp_133 is not _coconut_sentinel) and (_coconut_match_temp_134 is not _coconut_sentinel):  #386 (line in Coconut source)
                                _coconut_match_set_name_err = _coconut_match_temp_133  #386 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #386 (line in Coconut source)
                        if _coconut_case_match_check_3:  #386 (line in Coconut source)
                            if _coconut_match_set_name_err is not _coconut_sentinel:  #386 (line in Coconut source)
                                err = _coconut_match_set_name_err  #386 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #386 (line in Coconut source)
            return _coconut_tail_call(Left, ParseError(_position(name, inp, err.index), err.messages))  #387 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #383 (line in Coconut source)
        if TYPE_CHECKING:  #383 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Ok):  #383 (line in Coconut source)
                _coconut.match_already_handled()  #383 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_3, _Error):  #383 (line in Coconut source)
                _coconut.match_already_handled()  #383 (line in Coconut source)
            else:  #383 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #383 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #383 (line in Coconut source)

    raise TypeError("not a reply")  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #390 (line in Coconut source)

runP = runParser  #391 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def parse(p: T.Any, name: str, inp: str) -> Either:  #394 (line in Coconut source)
    """
    parse :: Parsec s () a -> SourceName -> s -> Either ParseError a
    """  #397 (line in Coconut source)
    return _coconut_tail_call(runParser, p, (), name, inp)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #400 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def parseTest(p: T.Any, inp: str) -> IO:  #401 (line in Coconut source)
    """
    parseTest :: Show a => Parsec s () a -> s -> IO ()
    -- prints the result, or the error
    """  #405 (line in Coconut source)
    _coconut_case_match_to_4 = parse(p, "", inp)  #406 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #407 (line in Coconut source)
    if TYPE_CHECKING:  #407 (line in Coconut source)
        x = _coconut_sentinel  #407 (line in Coconut source)
    _coconut_match_temp_136 = Right  #407 (line in Coconut source)
    _coconut_match_temp_135 = _coconut.getattr(_coconut_match_temp_136, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_136, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_136)  #407 (line in Coconut source)
    _coconut_case_match_check_4 = True  #407 (line in Coconut source)
    if _coconut_case_match_check_4:  #407 (line in Coconut source)
        _coconut_case_match_check_4 = False  #407 (line in Coconut source)
        if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #407 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #407 (line in Coconut source)
            if (_coconut_match_temp_135) and (_coconut.isinstance(_coconut_case_match_to_4, Right)) and (_coconut.len(_coconut_case_match_to_4) >= 1):  #407 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_4[0]  #407 (line in Coconut source)
                _coconut_match_temp_137 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 1  #407 (line in Coconut source)
                if _coconut_match_temp_137:  #407 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #407 (line in Coconut source)
            if _coconut_case_match_check_4:  #407 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #407 (line in Coconut source)
                    x = _coconut_match_set_name_x  #407 (line in Coconut source)

        if not _coconut_case_match_check_4:  #407 (line in Coconut source)
            if (not _coconut_match_temp_135) and (_coconut.isinstance(_coconut_case_match_to_4, Right)):  #407 (line in Coconut source)
                _coconut_case_match_check_4 = True  #407 (line in Coconut source)
            if _coconut_case_match_check_4:  #407 (line in Coconut source)
                _coconut_case_match_check_4 = False  #407 (line in Coconut source)
                if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #407 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #407 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #407 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_case_match_to_4  #407 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #407 (line in Coconut source)
                    if _coconut_case_match_check_4:  #407 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #407 (line in Coconut source)
                            x = _coconut_match_set_name_x  #407 (line in Coconut source)

                if not _coconut_case_match_check_4:  #407 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #407 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #407 (line in Coconut source)
                        _coconut_match_temp_138 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #407 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_138, _coconut.tuple):  #407 (line in Coconut source)
                            raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #407 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_138) < 1:  #407 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_138),))  #407 (line in Coconut source)
                        _coconut_match_temp_139 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_138[0], _coconut_sentinel)  #407 (line in Coconut source)
                        if _coconut_match_temp_139 is not _coconut_sentinel:  #407 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_139  #407 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #407 (line in Coconut source)
                    if _coconut_case_match_check_4:  #407 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #407 (line in Coconut source)
                            x = _coconut_match_set_name_x  #407 (line in Coconut source)




    if _coconut_case_match_check_4 is True:  #407 (line in Coconut source)
        return _coconut_tail_call(putStrLn, show(x))  #408 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #409 (line in Coconut source)
        if TYPE_CHECKING:  #409 (line in Coconut source)
            err = _coconut_sentinel  #409 (line in Coconut source)
        _coconut_match_temp_141 = Left  #409 (line in Coconut source)
        _coconut_match_temp_140 = _coconut.getattr(_coconut_match_temp_141, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_141)  #409 (line in Coconut source)
        _coconut_case_match_check_4 = True  #409 (line in Coconut source)
        if _coconut_case_match_check_4:  #409 (line in Coconut source)
            _coconut_case_match_check_4 = False  #409 (line in Coconut source)
            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #409 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #409 (line in Coconut source)
                if (_coconut_match_temp_140) and (_coconut.isinstance(_coconut_case_match_to_4, Left)) and (_coconut.len(_coconut_case_match_to_4) >= 1):  #409 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_case_match_to_4[0]  #409 (line in Coconut source)
                    _coconut_match_temp_142 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 1  #409 (line in Coconut source)
                    if _coconut_match_temp_142:  #409 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #409 (line in Coconut source)
                if _coconut_case_match_check_4:  #409 (line in Coconut source)
                    if _coconut_match_set_name_err is not _coconut_sentinel:  #409 (line in Coconut source)
                        err = _coconut_match_set_name_err  #409 (line in Coconut source)

            if not _coconut_case_match_check_4:  #409 (line in Coconut source)
                if (not _coconut_match_temp_140) and (_coconut.isinstance(_coconut_case_match_to_4, Left)):  #409 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #409 (line in Coconut source)
                if _coconut_case_match_check_4:  #409 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #409 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #409 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_sentinel  #409 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #409 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_case_match_to_4  #409 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #409 (line in Coconut source)
                        if _coconut_case_match_check_4:  #409 (line in Coconut source)
                            if _coconut_match_set_name_err is not _coconut_sentinel:  #409 (line in Coconut source)
                                err = _coconut_match_set_name_err  #409 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #409 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_sentinel  #409 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #409 (line in Coconut source)
                            _coconut_match_temp_143 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #409 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_143, _coconut.tuple):  #409 (line in Coconut source)
                                raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #409 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_143) < 1:  #409 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_143),))  #409 (line in Coconut source)
                            _coconut_match_temp_144 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_143[0], _coconut_sentinel)  #409 (line in Coconut source)
                            if _coconut_match_temp_144 is not _coconut_sentinel:  #409 (line in Coconut source)
                                _coconut_match_set_name_err = _coconut_match_temp_144  #409 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #409 (line in Coconut source)
                        if _coconut_case_match_check_4:  #409 (line in Coconut source)
                            if _coconut_match_set_name_err is not _coconut_sentinel:  #409 (line in Coconut source)
                                err = _coconut_match_set_name_err  #409 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #409 (line in Coconut source)
            return _coconut_tail_call(putStrLn, "parse error at " + str(err))  #410 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #406 (line in Coconut source)
        if TYPE_CHECKING:  #406 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Right):  #406 (line in Coconut source)
                _coconut.match_already_handled()  #406 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_4, Left):  #406 (line in Coconut source)
                _coconut.match_already_handled()  #406 (line in Coconut source)
            else:  #406 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #406 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #406 (line in Coconut source)

    raise TypeError("not an Either")  #411 (line in Coconut source)


# Primitive parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #416 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def _show_token(c: str) -> str:  #417 (line in Coconut source)
# how Parsec shows an unexpected character: as a one-Char String
    return _coconut_tail_call(show, c)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_token)  #421 (line in Coconut source)

def _show_char(c: str) -> str:  #422 (line in Coconut source)
# how Haskell shows a Char
    return "'" + show(c)[1:-1] + "'"  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_char)  #426 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parsec:  #427 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parsec s u Char
    """  #430 (line in Coconut source)
    return _coconut_tail_call(_Prim, _coconut_partial(_satisfy, pred))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #433 (line in Coconut source)

def _satisfy(pred: _coconut.typing.Callable[[str], bool], ctx: _Ctx, idx: int, user: T.Any) -> _Reply:  #434 (line in Coconut source)
    return (_Ok(ctx.inp[idx], idx + 1, user, _unknown(idx + 1)) if idx < len(ctx.inp) and pred(ctx.inp[idx]) else _Error(_Err(idx, (SysUnExpect(_show_token(ctx.inp[idx]) if idx < len(ctx.inp) else ""),)), False))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfy)  #440 (line in Coconut source)

@_coconut_tco  #441 (line in Coconut source)
def string(s: str) -> Parsec:  #441 (line in Coconut source)
    """
    string :: String -> Parsec s u String
    -- consumes input if it matches a nonempty prefix of s, even if it then
    --  fails (wrap it in try_ to backtrack, or use string_)
    """  #446 (line in Coconut source)
    return _coconut_tail_call(_Prim, _coconut_partial(_string, s))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #449 (line in Coconut source)

def _string(s: str, ctx: _Ctx, idx: int, user: T.Any) -> _Reply:  #450 (line in Coconut source)
    _coconut_where_matched_0 = next((i for i, (a, b) in enumerate(zip(s, ctx.inp[idx:])) if a != b), min(len(s), len(ctx.inp) - idx))  #456 (line in Coconut source)
    _coconut_where_found_0 = ctx.inp[idx + _coconut_where_matched_0:idx + _coconut_where_matched_0 + 1]  #459 (line in Coconut source)


    return (_Ok(s, idx + len(s), user, _unknown(idx + len(s))) if ctx.inp.startswith(s, idx) else _Error(_Err(idx, (SysUnExpect(_show_token(_coconut_where_found_0) if _coconut_where_found_0 else ""), Expect(show(s)))), _coconut_where_matched_0 > 0))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #450 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def string_(s: str) -> Parsec:  #462 (line in Coconut source)
    """
    string' :: String -> Parsec s u String
    -- like string, but doesn't consume input when it fails
    """  #466 (line in Coconut source)
    return _coconut_tail_call(try_, string(s))  #467 (line in Coconut source)


#: eof :: Parsec s u ()

if not TYPE_CHECKING: _coconut_lazy_annotate_def(string_)  #: -- succeeds only at the end of the input  #471 (line in Coconut source)

eof: Parsec = _Prim(lambda ctx, idx, user: (_Ok((), idx, user, _unknown(idx)) if idx >= len(ctx.inp) else _Error(_Err(idx, (UnExpect(_show_char(ctx.inp[idx])), Expect("end of input"))), False)))  #472 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #472 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def unexpected(msg: str) -> Parsec:  #479 (line in Coconut source)
    """
    unexpected :: String -> Parsec s u a
    -- fails (without consuming input) with "unexpected msg"
    """  #483 (line in Coconut source)
    return _coconut_tail_call(_Prim, lambda ctx, idx, user: _Error(_Err(idx, (UnExpect(msg),)), False))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #486 (line in Coconut source)

@_coconut_tco  #487 (line in Coconut source)
def parserFail(msg: str) -> Parsec:  #487 (line in Coconut source)
    """
    parserFail :: String -> Parsec s u a
    -- fails (without consuming input) with the message msg (also fail)
    """  #491 (line in Coconut source)
    return _coconut_tail_call(_Prim, lambda ctx, idx, user: _Error(_Err(idx, (Msg(msg),)), False))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserFail)  #494 (line in Coconut source)

@_coconut_tco  #495 (line in Coconut source)
def try_(p: T.Any) -> Parsec:  #495 (line in Coconut source)
    """
    try :: Parsec s u a -> Parsec s u a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #499 (line in Coconut source)
    return _coconut_tail_call(_Try, asParsec(p))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #502 (line in Coconut source)

@_coconut_tco  #503 (line in Coconut source)
def lookAhead(p: T.Any) -> Parsec:  #503 (line in Coconut source)
    """
    lookAhead :: Parsec s u a -> Parsec s u a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #508 (line in Coconut source)
    return _coconut_tail_call(_LookAhead, asParsec(p))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #511 (line in Coconut source)

@_coconut_tco  #512 (line in Coconut source)
def label(p: T.Any, msg: str) -> Parsec:  #512 (line in Coconut source)
    """
    label :: Parsec s u a -> String -> Parsec s u a
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    -- if p fails without consuming input, it says it expected msg
    """  #517 (line in Coconut source)
    return _coconut_tail_call(labels, p, (msg,))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #520 (line in Coconut source)

@_coconut_tco  #521 (line in Coconut source)
def labels(p: T.Any, msgs: T.Iterable[str]) -> Parsec:  #521 (line in Coconut source)
    """
    labels :: Parsec s u a -> [String] -> Parsec s u a
    """  #524 (line in Coconut source)
    return _coconut_tail_call(_Label, asParsec(p), tuple(msgs))  #525 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(labels)  #529 (line in Coconut source)

@_coconut_tco  #530 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p, msg) -> Parsec:  #530 (line in Coconut source)
    """
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    """  #533 (line in Coconut source)
    return _coconut_tail_call(label, p, msg)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #536 (line in Coconut source)

@_coconut_tco  #537 (line in Coconut source)
def many(p: T.Any) -> Parsec:  #537 (line in Coconut source)
    """
    many :: Parsec s u a -> Parsec s u [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #541 (line in Coconut source)
    return _coconut_tail_call(_Many, asParsec(p))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #544 (line in Coconut source)

@_coconut_tco  #545 (line in Coconut source)
def skipMany(p: T.Any) -> Parsec:  #545 (line in Coconut source)
    """
    skipMany :: Parsec s u a -> Parsec s u ()
    """  #548 (line in Coconut source)
    return _coconut_tail_call(many(p).__fmap__, const(()))  #549 (line in Coconut source)


# State and position:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #: getPosition :: Parsec s u SourcePos  #554 (line in Coconut source)

getPosition: Parsec = _Prim(lambda ctx, idx, user: _Ok(_position(ctx.name, ctx.inp, idx), idx, user, _unknown(idx)))  #555 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #555 (line in Coconut source)

#: getInput :: Parsec s u s
#: -- the rest of the input
getInput: Parsec = _Prim(lambda ctx, idx, user: _Ok(ctx.inp[idx:], idx, user, _unknown(idx)))  #559 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #559 (line in Coconut source)

#: getState :: Parsec s u u
getState: Parsec = _Prim(lambda ctx, idx, user: _Ok(user, idx, user, _unknown(idx)))  #562 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #562 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def putState(state: T.Any) -> Parsec:  #565 (line in Coconut source)
    """
    putState :: u -> Parsec s u ()
    """  #568 (line in Coconut source)
    return _coconut_tail_call(_Prim, lambda ctx, idx, user: _Ok((), idx, state, _unknown(idx)))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putState)  #571 (line in Coconut source)

@_coconut_tco  #572 (line in Coconut source)
def modifyState(func: T.Callable[[T.Any,], T.Any]) -> Parsec:  #572 (line in Coconut source)
    """
    modifyState :: (u -> u) -> Parsec s u ()
    """  #575 (line in Coconut source)
    return _coconut_tail_call(_Prim, lambda ctx, idx, user: _Ok((), idx, func(user), _unknown(idx)))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyState)  #578 (line in Coconut source)

setState = putState  #579 (line in Coconut source)
updateState = modifyState  #580 (line in Coconut source)


# Helpers for building parsers out of parsers:


@_coconut_tco  #586 (line in Coconut source)
def _then(p: T.Any, q: T.Any) -> Parsec:  #586 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__bind__, const(q))  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #589 (line in Coconut source)

@_coconut_tco  #590 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #590 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__alt__, q)  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #593 (line in Coconut source)

@_coconut_tco  #594 (line in Coconut source)
def _map(func: T.Callable[[T.Any,], T.Any], p: T.Any) -> Parsec:  #594 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__fmap__, func)  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #597 (line in Coconut source)

@_coconut_tco  #598 (line in Coconut source)
def _cons_onto(p: T.Any, rest: T.Any) -> Parsec:  #598 (line in Coconut source)
# x <- p; xs <- rest; return (x : xs)
    return _coconut_tail_call(asParsec(p).__bind__, lambda x: _map(lambda xs: [x,] + xs, rest))  #600 (line in Coconut source)


# Text.Parsec.Char:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_onto)  #605 (line in Coconut source)

@_coconut_tco  #606 (line in Coconut source)
def char(c: str) -> Parsec:  #606 (line in Coconut source)
    """
    char :: Char -> Parsec s u Char
    """  #609 (line in Coconut source)
    return _coconut_tail_call((_coconut_op_U3c_U3f_U3e), satisfy(((lambda _: _ == c) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == c))), show(c))  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #612 (line in Coconut source)

@_coconut_tco  #613 (line in Coconut source)
def oneOf(cs: str) -> Parsec:  #613 (line in Coconut source)
    """
    oneOf :: [Char] -> Parsec s u Char
    """  #616 (line in Coconut source)
    return _coconut_tail_call(satisfy, ((lambda _: _ in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in cs)))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #619 (line in Coconut source)

@_coconut_tco  #620 (line in Coconut source)
def noneOf(cs: str) -> Parsec:  #620 (line in Coconut source)
    """
    noneOf :: [Char] -> Parsec s u Char
    """  #623 (line in Coconut source)
    return _coconut_tail_call(satisfy, ((lambda _: _ not in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in cs)))  #624 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #: anyChar :: Parsec s u Char  #627 (line in Coconut source)

anyChar: Parsec = satisfy(const(True))  #628 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #628 (line in Coconut source)
anyToken = anyChar  #629 (line in Coconut source)

space: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isSpace), "space")  #631 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #631 (line in Coconut source)
spaces: Parsec = (_coconut_op_U3c_U3f_U3e)(skipMany(space), "white space")  #632 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #632 (line in Coconut source)
newline: Parsec = (_coconut_op_U3c_U3f_U3e)(char("\n"), "lf new-line")  #633 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #633 (line in Coconut source)
crlf: Parsec = (_coconut_op_U3c_U3f_U3e)(((_then)(char("\r"), char("\n"))), "crlf new-line")  #634 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #634 (line in Coconut source)
endOfLine: Parsec = (_coconut_op_U3c_U3f_U3e)(((_alt)(newline, crlf)), "new-line")  #635 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #635 (line in Coconut source)
tab: Parsec = (_coconut_op_U3c_U3f_U3e)(char("\t"), "tab")  #636 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #636 (line in Coconut source)
upper: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isUpper), "uppercase letter")  #637 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #637 (line in Coconut source)
lower: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isLower), "lowercase letter")  #638 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #638 (line in Coconut source)
alphaNum: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlphaNum), "letter or digit")  #639 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #639 (line in Coconut source)
letter: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha), "letter")  #640 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #640 (line in Coconut source)
digit: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isDigit), "digit")  #641 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #641 (line in Coconut source)
hexDigit: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isHexDigit), "hexadecimal digit")  #642 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #642 (line in Coconut source)
octDigit: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isOctDigit), "octal digit")  #643 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #643 (line in Coconut source)


# Text.Parsec.Combinator:


@_coconut_tco  #649 (line in Coconut source)
def choice(ps: T.Iterable[T.Any]) -> Parsec:  #649 (line in Coconut source)
    """
    choice :: [Parsec s u a] -> Parsec s u a
    """  #652 (line in Coconut source)
    return _coconut_tail_call(reduce, lambda acc, p: _alt(p, acc), reversed(list(ps)), parserZero)  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #655 (line in Coconut source)

@_coconut_tco  #656 (line in Coconut source)
def option(x: T.Any, p: T.Any) -> Parsec:  #656 (line in Coconut source)
    """
    option :: a -> Parsec s u a -> Parsec s u a
    """  #659 (line in Coconut source)
    return _coconut_tail_call(_alt, p, _Pure(x))  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #662 (line in Coconut source)

@_coconut_tco  #663 (line in Coconut source)
def optionMaybe(p: T.Any) -> Parsec:  #663 (line in Coconut source)
    """
    optionMaybe :: Parsec s u a -> Parsec s u (Maybe a)
    """  #666 (line in Coconut source)
    return _coconut_tail_call(option, nothing, _map(Just, p))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionMaybe)  #669 (line in Coconut source)

@_coconut_tco  #670 (line in Coconut source)
def optional(p: T.Any) -> Parsec:  #670 (line in Coconut source)
    """
    optional :: Parsec s u a -> Parsec s u ()
    """  #673 (line in Coconut source)
    return _coconut_tail_call(_alt, _then(p, _Pure(())), _Pure(()))  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #676 (line in Coconut source)

@_coconut_tco  #677 (line in Coconut source)
def between(open: T.Any, close: T.Any, p: T.Any) -> Parsec:  #677 (line in Coconut source)
    """
    between :: Parsec s u open -> Parsec s u close -> Parsec s u a -> Parsec s u a
    """  #680 (line in Coconut source)
    return _coconut_tail_call(_then, open, asParsec(p).__bind__(lambda x: _then(close, _Pure(x))))  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #683 (line in Coconut source)

@_coconut_tco  #684 (line in Coconut source)
def skipMany1(p: T.Any) -> Parsec:  #684 (line in Coconut source)
    """
    skipMany1 :: Parsec s u a -> Parsec s u ()
    """  #687 (line in Coconut source)
    return _coconut_tail_call(_then, p, skipMany(p))  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #690 (line in Coconut source)

@_coconut_tco  #691 (line in Coconut source)
def many1(p: T.Any) -> Parsec:  #691 (line in Coconut source)
    """
    many1 :: Parsec s u a -> Parsec s u [a]
    """  #694 (line in Coconut source)
    return _coconut_tail_call(_cons_onto, p, many(p))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #697 (line in Coconut source)

@_coconut_tco  #698 (line in Coconut source)
def sepBy1(p: T.Any, sep: T.Any) -> Parsec:  #698 (line in Coconut source)
    """
    sepBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #701 (line in Coconut source)
    return _coconut_tail_call(_cons_onto, p, many(_then(sep, p)))  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #704 (line in Coconut source)

@_coconut_tco  #705 (line in Coconut source)
def sepBy(p: T.Any, sep: T.Any) -> Parsec:  #705 (line in Coconut source)
    """
    sepBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #708 (line in Coconut source)
    return _coconut_tail_call(_alt, sepBy1(p, sep), _Pure([]))  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #711 (line in Coconut source)

@_coconut_tco  #712 (line in Coconut source)
def endBy1(p: T.Any, sep: T.Any) -> Parsec:  #712 (line in Coconut source)
    """
    endBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #715 (line in Coconut source)
    return _coconut_tail_call(many1, asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #718 (line in Coconut source)

@_coconut_tco  #719 (line in Coconut source)
def endBy(p: T.Any, sep: T.Any) -> Parsec:  #719 (line in Coconut source)
    """
    endBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #722 (line in Coconut source)
    return _coconut_tail_call(many, asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #725 (line in Coconut source)

@_coconut_tco  #726 (line in Coconut source)
def sepEndBy1(p: T.Any, sep: T.Any) -> Parsec:  #726 (line in Coconut source)
    """
    sepEndBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    -- separated by sep, optionally ending with it
    """  #730 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__bind__, lambda x: _alt(_then(sep, _map(lambda xs: [x,] + xs, lazy(lambda: sepEndBy(p, sep)))), _Pure([x,])))  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #733 (line in Coconut source)

@_coconut_tco  #734 (line in Coconut source)
def sepEndBy(p: T.Any, sep: T.Any) -> Parsec:  #734 (line in Coconut source)
    """
    sepEndBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #737 (line in Coconut source)
    return _coconut_tail_call(_alt, sepEndBy1(p, sep), _Pure([]))  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #740 (line in Coconut source)

def count(n: int, p: T.Any) -> Parsec:  #741 (line in Coconut source)
    """
    count :: Int -> Parsec s u a -> Parsec s u [a]
    -- p exactly n times
    """  #745 (line in Coconut source)
    return reduce(lambda acc, _: _cons_onto(p, acc), range(n), _Pure([])) if n > 0 else _Pure([])  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #748 (line in Coconut source)

@_coconut_tco  #749 (line in Coconut source)
def chainl1(p: T.Any, op: T.Any) -> Parsec:  #749 (line in Coconut source)
    """
    chainl1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined left-associatively
    """  #753 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__bind__, _coconut_partial(_chainl_rest, p, op))  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #756 (line in Coconut source)

@_coconut_tco  #757 (line in Coconut source)
def _chainl_rest(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #757 (line in Coconut source)
    return _coconut_tail_call(_alt, asParsec(op).__bind__(lambda f: asParsec(p).__bind__(lambda y: _chainl_rest(p, op, f(x, y)))), _Pure(x))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chainl_rest)  #760 (line in Coconut source)

@_coconut_tco  #761 (line in Coconut source)
def chainl(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #761 (line in Coconut source)
    """
    chainl :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #764 (line in Coconut source)
    return _coconut_tail_call(option, x, chainl1(p, op))  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #767 (line in Coconut source)

@_coconut_tco  #768 (line in Coconut source)
def chainr1(p: T.Any, op: T.Any) -> Parsec:  #768 (line in Coconut source)
    """
    chainr1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined right-associatively
    """  #772 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__bind__, lambda x: _alt(asParsec(op).__bind__(lambda f: _map(lambda y: f(x, y), lazy(lambda: chainr1(p, op)))), _Pure(x)))  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #777 (line in Coconut source)

@_coconut_tco  #778 (line in Coconut source)
def chainr(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #778 (line in Coconut source)
    """
    chainr :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #781 (line in Coconut source)
    return _coconut_tail_call(option, x, chainr1(p, op))  #782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #784 (line in Coconut source)

@_coconut_tco  #785 (line in Coconut source)
def manyTill(p: T.Any, end: T.Any) -> Parsec:  #785 (line in Coconut source)
    """
    manyTill :: Parsec s u a -> Parsec s u end -> Parsec s u [a]
    -- p until end succeeds (end's result is dropped)
    """  #789 (line in Coconut source)
    return _coconut_tail_call(_alt, _then(end, _Pure([])), _cons_onto(p, lazy(lambda: manyTill(p, end))))  #790 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #792 (line in Coconut source)

@_coconut_tco  #793 (line in Coconut source)
def notFollowedBy(p: T.Any) -> Parsec:  #793 (line in Coconut source)
    """
    notFollowedBy :: Show a => Parsec s u a -> Parsec s u ()
    -- succeeds (without consuming input) only if p fails
    """  #797 (line in Coconut source)
    return _coconut_tail_call(try_, _alt(try_(p).__bind__(lambda x: unexpected(_show_char(x) if (isinstance)(x, str) and len(x) == 1 else show(x))), _Pure(())))  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFollowedBy)  #805 (line in Coconut source)

__all__ = ["SourcePos", "sourceName", "sourceLine", "sourceColumn", "Message", "SysUnExpect", "UnExpect", "Expect", "Msg", "messageString", "ParseError", "errorPos", "errorMessages", "errorIsUnknown", "showErrorMessages", "Parsec", "Parser", "GenParser", "parserZero", "asParsec", "lazy", "runParser", "runP", "parse", "parseTest", "satisfy", "string", "string_", "eof", "unexpected", "parserFail", "try_", "lookAhead", "label", "labels", "_coconut_op_U3c_U3f_U3e", "many", "skipMany", "getPosition", "getInput", "getState", "putState", "modifyState", "setState", "updateState", "char", "oneOf", "noneOf", "anyChar", "anyToken", "space", "spaces", "newline", "crlf", "endOfLine", "tab", "upper", "lower", "alphaNum", "letter", "digit", "hexDigit", "octDigit", "choice", "option", "optionMaybe", "optional", "between", "skipMany1", "many1", "sepBy", "sepBy1", "endBy", "endBy1", "sepEndBy", "sepEndBy1", "count", "chainl", "chainl1", "chainr", "chainr1", "manyTill", "notFollowedBy"]  #806 (line in Coconut source)
