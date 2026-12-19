#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf53b502e

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../../prelude-source/Text/Parsec/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sourceName, sourceLine, sourceColumn,) = _coconut.data_field_getters(3)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __str__(self) -> str:  #49 (line in Coconut source)
        return ('"{_coconut_format_0}" '.format(_coconut_format_0=(self.sourceName)) if self.sourceName else "") + "(line {_coconut_format_0}, column {_coconut_format_1})".format(_coconut_format_0=(self.sourceLine), _coconut_format_1=(self.sourceColumn))  #50 (line in Coconut source)



def _position(name: str, inp: str, idx: int) -> SourcePos:  #53 (line in Coconut source)
    """The position of inp[idx]: tabs move to the next multiple of 8, plus 1, as in Parsec."""  #54 (line in Coconut source)
    _coconut_where_line_0 = inp.count("\n", 0, idx) + 1  #56 (line in Coconut source)
    _coconut_where_line_start_0 = inp.rfind("\n", 0, idx) + 1  #57 (line in Coconut source)


    return SourcePos(name, _coconut_where_line_0, reduce(_advance_column, inp[_coconut_where_line_start_0:idx], 1))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #53 (line in Coconut source)


def _advance_column(col: int, c: str) -> int:  #60 (line in Coconut source)
    return col + 8 - (col - 1) % 8 if c == "\t" else col + 1  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance_column)  #60 (line in Coconut source)


sourceName = ((lambda _coconut_obj: _coconut_obj.sourceName) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceName"))  #64 (line in Coconut source)
sourceLine = ((lambda _coconut_obj: _coconut_obj.sourceLine) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceLine"))  #65 (line in Coconut source)
sourceColumn = ((lambda _coconut_obj: _coconut_obj.sourceColumn) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceColumn"))  #66 (line in Coconut source)


# Errors:


class _coconut_union_Message(_coconut.union_base):  #72 (line in Coconut source)
    """
    data Message = SysUnExpect String | UnExpect String | Expect String | Message String
    -- (Message is Msg here, since a case can't share its type's name)
    """  #76 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_union_variants = ('SysUnExpect', 'UnExpect', 'Expect', 'Msg')  #72 (line in Coconut source)
_coconut_union_Message.__name__ = _coconut_union_Message.__qualname__ = _coconut_py_str('Message')  #72 (line in Coconut source)
class SysUnExpect(_coconut_union_Message, _coconut.typing.NamedTuple("SysUnExpect", [("msg", 'str')]), _coconut.union_variant):  #77 (line in Coconut source)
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
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class UnExpect(_coconut_union_Message, _coconut.typing.NamedTuple("UnExpect", [("msg", 'str')]), _coconut.union_variant):  #78 (line in Coconut source)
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
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class Expect(_coconut_union_Message, _coconut.typing.NamedTuple("Expect", [("msg", 'str')]), _coconut.union_variant):  #79 (line in Coconut source)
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
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

class Msg(_coconut_union_Message, _coconut.typing.NamedTuple("Msg", [("msg", 'str')]), _coconut.union_variant):  #80 (line in Coconut source)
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
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)



if TYPE_CHECKING:  #72 (line in Coconut source)
    Message = SysUnExpect | UnExpect | Expect | Msg  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    Message = _coconut_union_Message  #72 (line in Coconut source)

def messageString(m: Message) -> str:  #83 (line in Coconut source)
    """
    messageString :: Message -> String
    """  #86 (line in Coconut source)
    return m.msg  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(messageString)  #83 (line in Coconut source)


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
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index, messages,) = _coconut.data_field_getters(2)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)



@_coconut_tco  #96 (line in Coconut source)
def _unknown(idx: int) -> _Err:  #96 (line in Coconut source)
    return _coconut_tail_call(_Err, idx, ())  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _merge(e1: _Err, e2: _Err) -> _Err:  #99 (line in Coconut source)
    if e1.messages and not e2.messages:  #99 (line in Coconut source)
        return e1  #99 (line in Coconut source)
    if e2.messages and not e1.messages:  #99 (line in Coconut source)
        return e2  #99 (line in Coconut source)
    if e1.index == e2.index:  #99 (line in Coconut source)
        return _coconut_tail_call(_Err, e1.index, e1.messages + e2.messages)  #99 (line in Coconut source)
    if e1.index > e2.index:  #99 (line in Coconut source)
        return e1  #99 (line in Coconut source)
    return e2  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #99 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _set_expect(err: _Err, labels: T.Tuple[str, ...]) -> _Err:  #108 (line in Coconut source)
# setExpectErrors: replace err's Expect messages with labels
    return _coconut_tail_call(_Err, err.index, tuple((m for m in err.messages if not (isinstance)(m, Expect))) + (tuple((Expect(l) for l in labels)) or (Expect(""),)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_expect)  #108 (line in Coconut source)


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
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errorPos, messages,) = _coconut.data_field_getters(2)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)

    def __str__(self) -> str:  #124 (line in Coconut source)
        return str(self.errorPos) + ":" + showErrorMessages(self.messages)  #124 (line in Coconut source)



errorPos = ((lambda _coconut_obj: _coconut_obj.errorPos) if TYPE_CHECKING else _coconut.operator.attrgetter("errorPos"))  #127 (line in Coconut source)


def errorMessages(err: ParseError) -> T.List[Message]:  #130 (line in Coconut source)
    """
    errorMessages :: ParseError -> [Message]
    -- sorted by kind, as Parsec does
    """  #134 (line in Coconut source)
    return sorted(err.messages, key=lambda m: _message_order[type(m)])  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMessages)  #130 (line in Coconut source)


def errorIsUnknown(err: ParseError) -> bool:  #138 (line in Coconut source)
    """
    errorIsUnknown :: ParseError -> Bool
    """  #141 (line in Coconut source)
    return not err.messages  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorIsUnknown)  #138 (line in Coconut source)


def _clean(strs: _coconut.typing.Iterable[str]) -> T.List[str]:  #145 (line in Coconut source)
# nub . filter (not . null)
    return list(dict.fromkeys((s for s in strs if s)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean)  #145 (line in Coconut source)


def _commas_or(ms: T.List[str]) -> str:  #150 (line in Coconut source)
    return ("" if not ms else ms[0] if len(ms) == 1 else ", ".join(ms[:-1]) + " or " + ms[-1])  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commas_or)  #150 (line in Coconut source)


def _show_many(pre: str, msgs: _coconut.typing.Sequence[Message]) -> str:  #157 (line in Coconut source)
    _coconut_where_ms_0 = _clean((m.msg for m in msgs))  #159 (line in Coconut source)


    return "" if not _coconut_where_ms_0 else _commas_or(_coconut_where_ms_0) if not pre else pre + " " + _commas_or(_coconut_where_ms_0)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_many)  #157 (line in Coconut source)


def showErrorMessages(msgs: _coconut.typing.Iterable[Message]) -> str:  #162 (line in Coconut source)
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


    return ((("\n") + ("\n".join(_clean((_coconut_where_show_sys_0, _show_many("unexpected", _coconut_where_unexpect_0), _show_many("expecting", _coconut_where_expect_0), _show_many("", _coconut_where_other_0)))))) if _coconut_where_ordered_0 else "unknown parse error")  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showErrorMessages)  #162 (line in Coconut source)


class _coconut_union__Reply(_coconut.union_base):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        _coconut_union_variants = ('_Ok', '_Error')  #182 (line in Coconut source)
_coconut_union__Reply.__name__ = _coconut_union__Reply.__qualname__ = _coconut_py_str('_Reply')  #182 (line in Coconut source)
class _Ok(_coconut_union__Reply, _coconut.typing.NamedTuple("_Ok", [("value", 'T.Any'), ("index", 'int'), ("user", 'T.Any'), ("err", '_Err')]), _coconut.union_variant):  #183 (line in Coconut source)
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
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, index, user, err,) = _coconut.data_field_getters(4)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)

class _Error(_coconut_union__Reply, _coconut.typing.NamedTuple("_Error", [("err", '_Err'), ("consumed", 'bool')]), _coconut.union_variant):  #184 (line in Coconut source)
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
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, consumed,) = _coconut.data_field_getters(2)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)



if TYPE_CHECKING:  #182 (line in Coconut source)
    _Reply = _Ok | _Error  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    _Reply = _coconut_union__Reply  #182 (line in Coconut source)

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
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, name,) = _coconut.data_field_getters(2)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)



class _coconut_union_Parsec(_coconut.union_base):  #190 (line in Coconut source)
    """
    data Parsec s u a
    -- a parser of strs with user state; a Functor, Applicative, Monad,
    --  MonadFail, and Alternative (where <|> is Parsec's committed choice)
    """  #195 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pure', '_Lazy', '_Bind', '_Alt', '_Try', '_Label', '_LookAhead', '_Many')  #190 (line in Coconut source)

    @staticmethod  #207 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def __pure__(x: T.Any) -> Parsec:  #208 (line in Coconut source)
        return _coconut_tail_call(_Pure, x)  #208 (line in Coconut source)


    @staticmethod  #210 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def __fail__(msg: str) -> Parsec:  #211 (line in Coconut source)
        return _coconut_tail_call(parserFail, msg)  #211 (line in Coconut source)


    @staticmethod  #213 (line in Coconut source)
    def __empty__() -> Parsec:  #214 (line in Coconut source)
        return parserZero  #214 (line in Coconut source)


    @_coconut_tco  #216 (line in Coconut source)
    def __fmap__(self: Parsec, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #216 (line in Coconut source)
        return _coconut_tail_call(_Bind, self, _coconut_base_compose(func, (_Pure, 0, False)))  #217 (line in Coconut source)


    @_coconut_tco  #219 (line in Coconut source)
    def __ap__(self: Parsec, other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #219 (line in Coconut source)
        return _coconut_tail_call(_Bind, self, lambda f: asParsec(other).__fmap__(f))  #220 (line in Coconut source)


    @_coconut_tco  #222 (line in Coconut source)
    def __bind__(self: Parsec, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #222 (line in Coconut source)
        return _coconut_tail_call(_Bind, self, func)  #223 (line in Coconut source)


    @_coconut_tco  #225 (line in Coconut source)
    def __alt__(self: Parsec, other: T.Any) -> Parsec:  # pyright: ignore[reportGeneralTypeIssues]  #225 (line in Coconut source)
        return _coconut_tail_call(_Alt, self, asParsec(other))  #226 (line in Coconut source)


#: Parser a = Parsec String () a

_coconut_union_Parsec.__name__ = _coconut_union_Parsec.__qualname__ = _coconut_py_str('Parsec')  #190 (line in Coconut source)
class _Prim(_coconut_union_Parsec, _coconut.typing.NamedTuple("_Prim", [("run", '_coconut.typing.Callable[[_Ctx, int, T.Any], _Reply]')]), _coconut.union_variant):  #196 (line in Coconut source)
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
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)

class _Pure(_coconut_union_Parsec, _coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.union_variant):  #197 (line in Coconut source)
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
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)

class _Lazy(_coconut_union_Parsec, _coconut.typing.NamedTuple("_Lazy", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.union_variant):  #198 (line in Coconut source)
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
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)

class _Bind(_coconut_union_Parsec, _coconut.typing.NamedTuple("_Bind", [("p", 'Parsec'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #199 (line in Coconut source)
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
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, func,) = _coconut.data_field_getters(2)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)

class _Alt(_coconut_union_Parsec, _coconut.typing.NamedTuple("_Alt", [("left", 'Parsec'), ("right", 'Parsec')]), _coconut.union_variant):  #200 (line in Coconut source)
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
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)

class _Try(_coconut_union_Parsec, _coconut.typing.NamedTuple("_Try", [("inner", 'Parsec')]), _coconut.union_variant):  #201 (line in Coconut source)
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
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)

class _Label(_coconut_union_Parsec, _coconut.typing.NamedTuple("_Label", [("labelled", 'Parsec'), ("labels", 'T.Tuple[str, ...]')]), _coconut.union_variant):  #202 (line in Coconut source)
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
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labelled, labels,) = _coconut.data_field_getters(2)  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)

class _LookAhead(_coconut_union_Parsec, _coconut.typing.NamedTuple("_LookAhead", [("ahead", 'Parsec')]), _coconut.union_variant):  #203 (line in Coconut source)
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
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ahead,) = _coconut.data_field_getters(1)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)

class _Many(_coconut_union_Parsec, _coconut.typing.NamedTuple("_Many", [("repeated", 'Parsec')]), _coconut.union_variant):  #204 (line in Coconut source)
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
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated,) = _coconut.data_field_getters(1)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    Parsec = _Prim | _Pure | _Lazy | _Bind | _Alt | _Try | _Label | _LookAhead | _Many  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    Parsec = _coconut_union_Parsec  #190 (line in Coconut source)

Parser = Parsec  #230 (line in Coconut source)

#: GenParser tok st a = Parsec [tok] st a
GenParser = Parsec  #233 (line in Coconut source)


#: parserZero :: Parsec s u a
#: -- always fails, without consuming input or saying why (empty, mzero)
parserZero: Parsec = _Prim(lambda ctx, idx, user: _Error(_unknown(idx), False))  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def asParsec(p: T.Any) -> Parsec:  #241 (line in Coconut source)
    """
    asParsec :: Parsec s u a -> Parsec s u a
    -- resolves placeholders like pure(x) and empty to Parsec
    """  #245 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), p, parserZero)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asParsec)  #241 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def lazy(thunk: _coconut.typing.Callable[[], T.Any]) -> Parsec:  #249 (line in Coconut source)
    """
    lazy :: (() -> Parsec s u a) -> Parsec s u a
    -- the parser thunk() returns, built only when it runs (for recursive
    --  grammars, since Python evaluates p <|> q eagerly)
    """  #254 (line in Coconut source)
    return _coconut_tail_call(_Lazy, thunk)  #255 (line in Coconut source)


# The interpreter: _parse(node, ctx, idx, user, stack) runs node at idx,
# pushing a frame for each combinator it descends into; _reply pops the
# frames off again, each one turning its child's reply into its own. They
# call each other in tail position, so Coconut's TCO runs them as a loop,
# and the stack is a linked list of (frame, rest) pairs.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lazy)  #249 (line in Coconut source)


class _coconut_union__Frame(_coconut.union_base):  #265 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        _coconut_union_variants = ('_BindK', '_ThenK', '_AltK', '_OrElseK', '_TryK', '_LabelK', '_LookAheadK', '_ManyK')  #265 (line in Coconut source)
_coconut_union__Frame.__name__ = _coconut_union__Frame.__qualname__ = _coconut_py_str('_Frame')  #265 (line in Coconut source)
class _BindK(_coconut_union__Frame, _coconut.typing.NamedTuple("_BindK", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("start", 'int')]), _coconut.union_variant):  #266 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ('func', 'start')  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, start,) = _coconut.data_field_getters(2)  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)

class _ThenK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ThenK", [("start", 'int'), ("mid", 'int'), ("err", '_Err')]), _coconut.union_variant):  #267 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('start', 'mid', 'err')  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, mid, err,) = _coconut.data_field_getters(3)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)

class _AltK(_coconut_union__Frame, _coconut.typing.NamedTuple("_AltK", [("right", 'Parsec'), ("start", 'int'), ("user", 'T.Any')]), _coconut.union_variant):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ('right', 'start', 'user')  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, start, user,) = _coconut.data_field_getters(3)  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)

class _OrElseK(_coconut_union__Frame, _coconut.typing.NamedTuple("_OrElseK", [("start", 'int'), ("err", '_Err')]), _coconut.union_variant):  #269 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ('start', 'err')  #269 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, err,) = _coconut.data_field_getters(2)  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)

class _TryK(_coconut_union__Frame, _coconut.collections.namedtuple("_TryK", ()), _coconut.union_variant):  #270 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ()  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)

class _LabelK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LabelK", [("labels", 'T.Tuple[str, ...]'), ("start", 'int')]), _coconut.union_variant):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('labels', 'start')  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (labels, start,) = _coconut.data_field_getters(2)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)

class _LookAheadK(_coconut_union__Frame, _coconut.typing.NamedTuple("_LookAheadK", [("start", 'int'), ("user", 'T.Any')]), _coconut.union_variant):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ('start', 'user')  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, user,) = _coconut.data_field_getters(2)  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)

class _ManyK(_coconut_union__Frame, _coconut.typing.NamedTuple("_ManyK", [("repeated", 'Parsec'), ("items", 'T.Tuple[T.Any, ...]'), ("start", 'int'), ("user", 'T.Any')]), _coconut.union_variant):  #273 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ('repeated', 'items', 'start', 'user')  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repeated, items, start, user,) = _coconut.data_field_getters(4)  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)



if TYPE_CHECKING:  #265 (line in Coconut source)
    _Frame = _BindK | _ThenK | _AltK | _OrElseK | _TryK | _LabelK | _LookAheadK | _ManyK  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    _Frame = _coconut_union__Frame  #265 (line in Coconut source)

if TYPE_CHECKING:  #276 (line in Coconut source)
    _Stack: _coconut.typing.TypeAlias = 'T.Tuple[T.Any, ...]'  #276 (line in Coconut source)
else:  #276 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #276 (line in Coconut source)



@_coconut_tco  #279 (line in Coconut source)
def _parse(node: Parsec, ctx: _Ctx, idx: int, user: T.Any, stack: _Stack) -> _Reply:  #279 (line in Coconut source)
    while True:  #279 (line in Coconut source)
        _coconut_case_match_to_0 = node  #280 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #281 (line in Coconut source)
        if TYPE_CHECKING:  #281 (line in Coconut source)
            run = _coconut_sentinel  #281 (line in Coconut source)
        _coconut_match_temp_0 = _Prim  #281 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #281 (line in Coconut source)
        _coconut_case_match_check_0 = True  #281 (line in Coconut source)
        if _coconut_case_match_check_0:  #281 (line in Coconut source)
            _coconut_case_match_check_0 = False  #281 (line in Coconut source)
            if not _coconut_case_match_check_0:  #281 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #281 (line in Coconut source)
                if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_0, _Prim)):  #281 (line in Coconut source)
                    if TYPE_CHECKING:  #281 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_case_match_to_0  #281 (line in Coconut source)
                    else:  #281 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #281 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_2) >= 1:  #281 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_2[0]  #281 (line in Coconut source)
                        _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 1  #281 (line in Coconut source)
                        if _coconut_match_temp_3:  #281 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #281 (line in Coconut source)
                if _coconut_case_match_check_0:  #281 (line in Coconut source)
                    if _coconut_match_set_name_run is not _coconut_sentinel:  #281 (line in Coconut source)
                        run = _coconut_match_set_name_run  #281 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #281 (line in Coconut source)
                if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_0, _Prim)):  #281 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_self_match(_Prim, _coconut_case_match_to_0)  # type: _coconut.bool  #281 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #281 (line in Coconut source)
                if _coconut_case_match_check_0:  #281 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #281 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #281 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_sentinel  #281 (line in Coconut source)
                        if _coconut_match_temp_4:  #281 (line in Coconut source)
                            _coconut_match_set_name_run = _coconut_case_match_to_0  #281 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #281 (line in Coconut source)
                        if _coconut_case_match_check_0:  #281 (line in Coconut source)
                            if _coconut_match_set_name_run is not _coconut_sentinel:  #281 (line in Coconut source)
                                run = _coconut_match_set_name_run  #281 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #281 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_sentinel  #281 (line in Coconut source)
                        if not _coconut_match_temp_4:  #281 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(_Prim, '__match_args__', ())  # type: _coconut.typing.Any  #281 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #281 (line in Coconut source)
                                raise _coconut.TypeError("_Prim.__match_args__ must be a tuple")  #281 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 1:  #281 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Prim' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #281 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #281 (line in Coconut source)
                            if _coconut_match_temp_6 is not _coconut_sentinel:  #281 (line in Coconut source)
                                _coconut_match_set_name_run = _coconut_match_temp_6  #281 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #281 (line in Coconut source)
                        if _coconut_case_match_check_0:  #281 (line in Coconut source)
                            if _coconut_match_set_name_run is not _coconut_sentinel:  #281 (line in Coconut source)
                                run = _coconut_match_set_name_run  #281 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #281 (line in Coconut source)
            return _coconut_tail_call(_reply, run(ctx, idx, user), ctx, stack)  #282 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                x = _coconut_sentinel  #283 (line in Coconut source)
            _coconut_match_temp_7 = _Pure  #283 (line in Coconut source)
            _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #283 (line in Coconut source)
            _coconut_case_match_check_0 = True  #283 (line in Coconut source)
            if _coconut_case_match_check_0:  #283 (line in Coconut source)
                _coconut_case_match_check_0 = False  #283 (line in Coconut source)
                if not _coconut_case_match_check_0:  #283 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #283 (line in Coconut source)
                    if (_coconut_match_temp_8) and (_coconut.isinstance(_coconut_case_match_to_0, _Pure)):  #283 (line in Coconut source)
                        if TYPE_CHECKING:  #283 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_case_match_to_0  #283 (line in Coconut source)
                        else:  #283 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #283 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_9) >= 1:  #283 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #283 (line in Coconut source)
                            _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #283 (line in Coconut source)
                            if _coconut_match_temp_10:  #283 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #283 (line in Coconut source)
                    if _coconut_case_match_check_0:  #283 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #283 (line in Coconut source)
                            x = _coconut_match_set_name_x  #283 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #283 (line in Coconut source)
                    if (not _coconut_match_temp_8) and (_coconut.isinstance(_coconut_case_match_to_0, _Pure)):  #283 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_self_match(_Pure, _coconut_case_match_to_0)  # type: _coconut.bool  #283 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #283 (line in Coconut source)
                    if _coconut_case_match_check_0:  #283 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #283 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #283 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #283 (line in Coconut source)
                            if _coconut_match_temp_11:  #283 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_case_match_to_0  #283 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #283 (line in Coconut source)
                            if _coconut_case_match_check_0:  #283 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #283 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #283 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #283 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #283 (line in Coconut source)
                            if not _coconut_match_temp_11:  #283 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut.getattr(_Pure, '__match_args__', ())  # type: _coconut.typing.Any  #283 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #283 (line in Coconut source)
                                    raise _coconut.TypeError("_Pure.__match_args__ must be a tuple")  #283 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_12) < 1:  #283 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #283 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_12[0], _coconut_sentinel)  #283 (line in Coconut source)
                                if _coconut_match_temp_13 is not _coconut_sentinel:  #283 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_13  #283 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #283 (line in Coconut source)
                            if _coconut_case_match_check_0:  #283 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #283 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #283 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #283 (line in Coconut source)
                return _coconut_tail_call(_reply, _Ok(x, idx, user, _unknown(idx)), ctx, stack)  #284 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                thunk = _coconut_sentinel  #285 (line in Coconut source)
            _coconut_match_temp_14 = _Lazy  #285 (line in Coconut source)
            _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_14, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_14)  #285 (line in Coconut source)
            _coconut_case_match_check_0 = True  #285 (line in Coconut source)
            if _coconut_case_match_check_0:  #285 (line in Coconut source)
                _coconut_case_match_check_0 = False  #285 (line in Coconut source)
                if not _coconut_case_match_check_0:  #285 (line in Coconut source)
                    _coconut_match_set_name_thunk = _coconut_sentinel  #285 (line in Coconut source)
                    if (_coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_0, _Lazy)):  #285 (line in Coconut source)
                        if TYPE_CHECKING:  #285 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_case_match_to_0  #285 (line in Coconut source)
                        else:  #285 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #285 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_16) >= 1:  #285 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_match_temp_16[0]  #285 (line in Coconut source)
                            _coconut_match_temp_17 = (_coconut.len(_coconut_match_temp_16) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_16) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_16[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_16) == 1  #285 (line in Coconut source)
                            if _coconut_match_temp_17:  #285 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #285 (line in Coconut source)
                    if _coconut_case_match_check_0:  #285 (line in Coconut source)
                        if _coconut_match_set_name_thunk is not _coconut_sentinel:  #285 (line in Coconut source)
                            thunk = _coconut_match_set_name_thunk  #285 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #285 (line in Coconut source)
                    if (not _coconut_match_temp_15) and (_coconut.isinstance(_coconut_case_match_to_0, _Lazy)):  #285 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_self_match(_Lazy, _coconut_case_match_to_0)  # type: _coconut.bool  #285 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #285 (line in Coconut source)
                    if _coconut_case_match_check_0:  #285 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #285 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #285 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_sentinel  #285 (line in Coconut source)
                            if _coconut_match_temp_18:  #285 (line in Coconut source)
                                _coconut_match_set_name_thunk = _coconut_case_match_to_0  #285 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #285 (line in Coconut source)
                            if _coconut_case_match_check_0:  #285 (line in Coconut source)
                                if _coconut_match_set_name_thunk is not _coconut_sentinel:  #285 (line in Coconut source)
                                    thunk = _coconut_match_set_name_thunk  #285 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #285 (line in Coconut source)
                            _coconut_match_set_name_thunk = _coconut_sentinel  #285 (line in Coconut source)
                            if not _coconut_match_temp_18:  #285 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut.getattr(_Lazy, '__match_args__', ())  # type: _coconut.typing.Any  #285 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple):  #285 (line in Coconut source)
                                    raise _coconut.TypeError("_Lazy.__match_args__ must be a tuple")  #285 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_19) < 1:  #285 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Lazy' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #285 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_19[0], _coconut_sentinel)  #285 (line in Coconut source)
                                if _coconut_match_temp_20 is not _coconut_sentinel:  #285 (line in Coconut source)
                                    _coconut_match_set_name_thunk = _coconut_match_temp_20  #285 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #285 (line in Coconut source)
                            if _coconut_case_match_check_0:  #285 (line in Coconut source)
                                if _coconut_match_set_name_thunk is not _coconut_sentinel:  #285 (line in Coconut source)
                                    thunk = _coconut_match_set_name_thunk  #285 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #285 (line in Coconut source)
                try:  #286 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #286 (line in Coconut source)
                except _coconut.NameError:  #286 (line in Coconut source)
                    _coconut_tre_check_0 = False  #286 (line in Coconut source)
                if _coconut_tre_check_0:  #286 (line in Coconut source)
                    (node, ctx, idx, user, stack,) = (asParsec(thunk()), ctx, idx, user, stack,)  #286 (line in Coconut source)
                    continue  #286 (line in Coconut source)
                else:  #286 (line in Coconut source)
                    return _coconut_tail_call(_parse, asParsec(thunk()), ctx, idx, user, stack)  #286 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                p = _coconut_sentinel  #287 (line in Coconut source)
                func = _coconut_sentinel  #287 (line in Coconut source)
            _coconut_match_temp_21 = _Bind  #287 (line in Coconut source)
            _coconut_match_temp_22 = _coconut.getattr(_coconut_match_temp_21, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_21)  #287 (line in Coconut source)
            _coconut_case_match_check_0 = True  #287 (line in Coconut source)
            if _coconut_case_match_check_0:  #287 (line in Coconut source)
                _coconut_case_match_check_0 = False  #287 (line in Coconut source)
                if not _coconut_case_match_check_0:  #287 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #287 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #287 (line in Coconut source)
                    if (_coconut_match_temp_22) and (_coconut.isinstance(_coconut_case_match_to_0, _Bind)):  #287 (line in Coconut source)
                        if TYPE_CHECKING:  #287 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_case_match_to_0  #287 (line in Coconut source)
                        else:  #287 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #287 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_23) >= 2:  #287 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_23[0]  #287 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_23[1]  #287 (line in Coconut source)
                            _coconut_match_temp_24 = (_coconut.len(_coconut_match_temp_23) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_23) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_23[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_23) == 2  #287 (line in Coconut source)
                            if _coconut_match_temp_24:  #287 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #287 (line in Coconut source)
                    if _coconut_case_match_check_0:  #287 (line in Coconut source)
                        if _coconut_match_set_name_p is not _coconut_sentinel:  #287 (line in Coconut source)
                            p = _coconut_match_set_name_p  #287 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #287 (line in Coconut source)
                            func = _coconut_match_set_name_func  #287 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #287 (line in Coconut source)
                    if (not _coconut_match_temp_22) and (_coconut.isinstance(_coconut_case_match_to_0, _Bind)):  #287 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_self_match(_Bind, _coconut_case_match_to_0)  # type: _coconut.bool  #287 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #287 (line in Coconut source)
                    if _coconut_case_match_check_0:  #287 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #287 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #287 (line in Coconut source)
                            if _coconut_match_temp_25:  #287 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports 1)")  #287 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #287 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #287 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_sentinel  #287 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_sentinel  #287 (line in Coconut source)
                            if not _coconut_match_temp_25:  #287 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut.getattr(_Bind, '__match_args__', ())  # type: _coconut.typing.Any  #287 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_26, _coconut.tuple):  #287 (line in Coconut source)
                                    raise _coconut.TypeError("_Bind.__match_args__ must be a tuple")  #287 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_26) < 2:  #287 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_26),))  #287 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_26[0], _coconut_sentinel)  #287 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_26[1], _coconut_sentinel)  #287 (line in Coconut source)
                                if (_coconut_match_temp_27 is not _coconut_sentinel) and (_coconut_match_temp_28 is not _coconut_sentinel):  #287 (line in Coconut source)
                                    _coconut_match_set_name_p = _coconut_match_temp_27  #287 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_28  #287 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #287 (line in Coconut source)
                            if _coconut_case_match_check_0:  #287 (line in Coconut source)
                                if _coconut_match_set_name_p is not _coconut_sentinel:  #287 (line in Coconut source)
                                    p = _coconut_match_set_name_p  #287 (line in Coconut source)
                                if _coconut_match_set_name_func is not _coconut_sentinel:  #287 (line in Coconut source)
                                    func = _coconut_match_set_name_func  #287 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #287 (line in Coconut source)
                try:  #288 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #288 (line in Coconut source)
                except _coconut.NameError:  #288 (line in Coconut source)
                    _coconut_tre_check_0 = False  #288 (line in Coconut source)
                if _coconut_tre_check_0:  #288 (line in Coconut source)
                    (node, ctx, idx, user, stack,) = (p, ctx, idx, user, (_BindK(func, idx), stack),)  #288 (line in Coconut source)
                    continue  #288 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    return _coconut_tail_call(_parse, p, ctx, idx, user, (_BindK(func, idx), stack))  #288 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                left = _coconut_sentinel  #289 (line in Coconut source)
                right = _coconut_sentinel  #289 (line in Coconut source)
            _coconut_match_temp_29 = _Alt  #289 (line in Coconut source)
            _coconut_match_temp_30 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #289 (line in Coconut source)
            _coconut_case_match_check_0 = True  #289 (line in Coconut source)
            if _coconut_case_match_check_0:  #289 (line in Coconut source)
                _coconut_case_match_check_0 = False  #289 (line in Coconut source)
                if not _coconut_case_match_check_0:  #289 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_sentinel  #289 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_sentinel  #289 (line in Coconut source)
                    if (_coconut_match_temp_30) and (_coconut.isinstance(_coconut_case_match_to_0, _Alt)):  #289 (line in Coconut source)
                        if TYPE_CHECKING:  #289 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_case_match_to_0  #289 (line in Coconut source)
                        else:  #289 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #289 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_31) >= 2:  #289 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_31[0]  #289 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_31[1]  #289 (line in Coconut source)
                            _coconut_match_temp_32 = (_coconut.len(_coconut_match_temp_31) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_31) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_31[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_31) == 2  #289 (line in Coconut source)
                            if _coconut_match_temp_32:  #289 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #289 (line in Coconut source)
                    if _coconut_case_match_check_0:  #289 (line in Coconut source)
                        if _coconut_match_set_name_left is not _coconut_sentinel:  #289 (line in Coconut source)
                            left = _coconut_match_set_name_left  #289 (line in Coconut source)
                        if _coconut_match_set_name_right is not _coconut_sentinel:  #289 (line in Coconut source)
                            right = _coconut_match_set_name_right  #289 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #289 (line in Coconut source)
                    if (not _coconut_match_temp_30) and (_coconut.isinstance(_coconut_case_match_to_0, _Alt)):  #289 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_self_match(_Alt, _coconut_case_match_to_0)  # type: _coconut.bool  #289 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #289 (line in Coconut source)
                    if _coconut_case_match_check_0:  #289 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #289 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #289 (line in Coconut source)
                            if _coconut_match_temp_33:  #289 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports 1)")  #289 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #289 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #289 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_sentinel  #289 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_sentinel  #289 (line in Coconut source)
                            if not _coconut_match_temp_33:  #289 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut.getattr(_Alt, '__match_args__', ())  # type: _coconut.typing.Any  #289 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_34, _coconut.tuple):  #289 (line in Coconut source)
                                    raise _coconut.TypeError("_Alt.__match_args__ must be a tuple")  #289 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_34) < 2:  #289 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alt' only supports %s)" % (_coconut.len(_coconut_match_temp_34),))  #289 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_34[0], _coconut_sentinel)  #289 (line in Coconut source)
                                _coconut_match_temp_36 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_34[1], _coconut_sentinel)  #289 (line in Coconut source)
                                if (_coconut_match_temp_35 is not _coconut_sentinel) and (_coconut_match_temp_36 is not _coconut_sentinel):  #289 (line in Coconut source)
                                    _coconut_match_set_name_left = _coconut_match_temp_35  #289 (line in Coconut source)
                                    _coconut_match_set_name_right = _coconut_match_temp_36  #289 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #289 (line in Coconut source)
                            if _coconut_case_match_check_0:  #289 (line in Coconut source)
                                if _coconut_match_set_name_left is not _coconut_sentinel:  #289 (line in Coconut source)
                                    left = _coconut_match_set_name_left  #289 (line in Coconut source)
                                if _coconut_match_set_name_right is not _coconut_sentinel:  #289 (line in Coconut source)
                                    right = _coconut_match_set_name_right  #289 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #289 (line in Coconut source)
                try:  #290 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #290 (line in Coconut source)
                except _coconut.NameError:  #290 (line in Coconut source)
                    _coconut_tre_check_0 = False  #290 (line in Coconut source)
                if _coconut_tre_check_0:  #290 (line in Coconut source)
                    (node, ctx, idx, user, stack,) = (left, ctx, idx, user, (_AltK(right, idx, user), stack),)  #290 (line in Coconut source)
                    continue  #290 (line in Coconut source)
                else:  #290 (line in Coconut source)
                    return _coconut_tail_call(_parse, left, ctx, idx, user, (_AltK(right, idx, user), stack))  #290 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                inner = _coconut_sentinel  #291 (line in Coconut source)
            _coconut_match_temp_37 = _Try  #291 (line in Coconut source)
            _coconut_match_temp_38 = _coconut.getattr(_coconut_match_temp_37, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_37)  #291 (line in Coconut source)
            _coconut_case_match_check_0 = True  #291 (line in Coconut source)
            if _coconut_case_match_check_0:  #291 (line in Coconut source)
                _coconut_case_match_check_0 = False  #291 (line in Coconut source)
                if not _coconut_case_match_check_0:  #291 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #291 (line in Coconut source)
                    if (_coconut_match_temp_38) and (_coconut.isinstance(_coconut_case_match_to_0, _Try)):  #291 (line in Coconut source)
                        if TYPE_CHECKING:  #291 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_case_match_to_0  #291 (line in Coconut source)
                        else:  #291 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #291 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_39) >= 1:  #291 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_39[0]  #291 (line in Coconut source)
                            _coconut_match_temp_40 = (_coconut.len(_coconut_match_temp_39) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_39) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_39[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_39) == 1  #291 (line in Coconut source)
                            if _coconut_match_temp_40:  #291 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #291 (line in Coconut source)
                    if _coconut_case_match_check_0:  #291 (line in Coconut source)
                        if _coconut_match_set_name_inner is not _coconut_sentinel:  #291 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #291 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #291 (line in Coconut source)
                    if (not _coconut_match_temp_38) and (_coconut.isinstance(_coconut_case_match_to_0, _Try)):  #291 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_self_match(_Try, _coconut_case_match_to_0)  # type: _coconut.bool  #291 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #291 (line in Coconut source)
                    if _coconut_case_match_check_0:  #291 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #291 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #291 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_sentinel  #291 (line in Coconut source)
                            if _coconut_match_temp_41:  #291 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_case_match_to_0  #291 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #291 (line in Coconut source)
                            if _coconut_case_match_check_0:  #291 (line in Coconut source)
                                if _coconut_match_set_name_inner is not _coconut_sentinel:  #291 (line in Coconut source)
                                    inner = _coconut_match_set_name_inner  #291 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #291 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_sentinel  #291 (line in Coconut source)
                            if not _coconut_match_temp_41:  #291 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut.getattr(_Try, '__match_args__', ())  # type: _coconut.typing.Any  #291 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_42, _coconut.tuple):  #291 (line in Coconut source)
                                    raise _coconut.TypeError("_Try.__match_args__ must be a tuple")  #291 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_42) < 1:  #291 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Try' only supports %s)" % (_coconut.len(_coconut_match_temp_42),))  #291 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_42[0], _coconut_sentinel)  #291 (line in Coconut source)
                                if _coconut_match_temp_43 is not _coconut_sentinel:  #291 (line in Coconut source)
                                    _coconut_match_set_name_inner = _coconut_match_temp_43  #291 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #291 (line in Coconut source)
                            if _coconut_case_match_check_0:  #291 (line in Coconut source)
                                if _coconut_match_set_name_inner is not _coconut_sentinel:  #291 (line in Coconut source)
                                    inner = _coconut_match_set_name_inner  #291 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #291 (line in Coconut source)
                try:  #292 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #292 (line in Coconut source)
                except _coconut.NameError:  #292 (line in Coconut source)
                    _coconut_tre_check_0 = False  #292 (line in Coconut source)
                if _coconut_tre_check_0:  #292 (line in Coconut source)
                    (node, ctx, idx, user, stack,) = (inner, ctx, idx, user, (_TryK(), stack),)  #292 (line in Coconut source)
                    continue  #292 (line in Coconut source)
                else:  #292 (line in Coconut source)
                    return _coconut_tail_call(_parse, inner, ctx, idx, user, (_TryK(), stack))  #292 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #293 (line in Coconut source)
            if TYPE_CHECKING:  #293 (line in Coconut source)
                labelled = _coconut_sentinel  #293 (line in Coconut source)
                labels = _coconut_sentinel  #293 (line in Coconut source)
            _coconut_match_temp_44 = _Label  #293 (line in Coconut source)
            _coconut_match_temp_45 = _coconut.getattr(_coconut_match_temp_44, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_44)  #293 (line in Coconut source)
            _coconut_case_match_check_0 = True  #293 (line in Coconut source)
            if _coconut_case_match_check_0:  #293 (line in Coconut source)
                _coconut_case_match_check_0 = False  #293 (line in Coconut source)
                if not _coconut_case_match_check_0:  #293 (line in Coconut source)
                    _coconut_match_set_name_labelled = _coconut_sentinel  #293 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_sentinel  #293 (line in Coconut source)
                    if (_coconut_match_temp_45) and (_coconut.isinstance(_coconut_case_match_to_0, _Label)):  #293 (line in Coconut source)
                        if TYPE_CHECKING:  #293 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_case_match_to_0  #293 (line in Coconut source)
                        else:  #293 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #293 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_46) >= 2:  #293 (line in Coconut source)
                            _coconut_match_set_name_labelled = _coconut_match_temp_46[0]  #293 (line in Coconut source)
                            _coconut_match_set_name_labels = _coconut_match_temp_46[1]  #293 (line in Coconut source)
                            _coconut_match_temp_47 = (_coconut.len(_coconut_match_temp_46) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_46) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_46[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_46) == 2  #293 (line in Coconut source)
                            if _coconut_match_temp_47:  #293 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #293 (line in Coconut source)
                    if _coconut_case_match_check_0:  #293 (line in Coconut source)
                        if _coconut_match_set_name_labelled is not _coconut_sentinel:  #293 (line in Coconut source)
                            labelled = _coconut_match_set_name_labelled  #293 (line in Coconut source)
                        if _coconut_match_set_name_labels is not _coconut_sentinel:  #293 (line in Coconut source)
                            labels = _coconut_match_set_name_labels  #293 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #293 (line in Coconut source)
                    if (not _coconut_match_temp_45) and (_coconut.isinstance(_coconut_case_match_to_0, _Label)):  #293 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_self_match(_Label, _coconut_case_match_to_0)  # type: _coconut.bool  #293 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #293 (line in Coconut source)
                    if _coconut_case_match_check_0:  #293 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #293 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #293 (line in Coconut source)
                            if _coconut_match_temp_48:  #293 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Label' only supports 1)")  #293 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #293 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #293 (line in Coconut source)
                            _coconut_match_set_name_labelled = _coconut_sentinel  #293 (line in Coconut source)
                            _coconut_match_set_name_labels = _coconut_sentinel  #293 (line in Coconut source)
                            if not _coconut_match_temp_48:  #293 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut.getattr(_Label, '__match_args__', ())  # type: _coconut.typing.Any  #293 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_49, _coconut.tuple):  #293 (line in Coconut source)
                                    raise _coconut.TypeError("_Label.__match_args__ must be a tuple")  #293 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_49) < 2:  #293 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Label' only supports %s)" % (_coconut.len(_coconut_match_temp_49),))  #293 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_49[0], _coconut_sentinel)  #293 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_49[1], _coconut_sentinel)  #293 (line in Coconut source)
                                if (_coconut_match_temp_50 is not _coconut_sentinel) and (_coconut_match_temp_51 is not _coconut_sentinel):  #293 (line in Coconut source)
                                    _coconut_match_set_name_labelled = _coconut_match_temp_50  #293 (line in Coconut source)
                                    _coconut_match_set_name_labels = _coconut_match_temp_51  #293 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #293 (line in Coconut source)
                            if _coconut_case_match_check_0:  #293 (line in Coconut source)
                                if _coconut_match_set_name_labelled is not _coconut_sentinel:  #293 (line in Coconut source)
                                    labelled = _coconut_match_set_name_labelled  #293 (line in Coconut source)
                                if _coconut_match_set_name_labels is not _coconut_sentinel:  #293 (line in Coconut source)
                                    labels = _coconut_match_set_name_labels  #293 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #293 (line in Coconut source)
                try:  #294 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #294 (line in Coconut source)
                except _coconut.NameError:  #294 (line in Coconut source)
                    _coconut_tre_check_0 = False  #294 (line in Coconut source)
                if _coconut_tre_check_0:  #294 (line in Coconut source)
                    (node, ctx, idx, user, stack,) = (labelled, ctx, idx, user, (_LabelK(labels, idx), stack),)  #294 (line in Coconut source)
                    continue  #294 (line in Coconut source)
                else:  #294 (line in Coconut source)
                    return _coconut_tail_call(_parse, labelled, ctx, idx, user, (_LabelK(labels, idx), stack))  #294 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                ahead = _coconut_sentinel  #295 (line in Coconut source)
            _coconut_match_temp_52 = _LookAhead  #295 (line in Coconut source)
            _coconut_match_temp_53 = _coconut.getattr(_coconut_match_temp_52, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_52)  #295 (line in Coconut source)
            _coconut_case_match_check_0 = True  #295 (line in Coconut source)
            if _coconut_case_match_check_0:  #295 (line in Coconut source)
                _coconut_case_match_check_0 = False  #295 (line in Coconut source)
                if not _coconut_case_match_check_0:  #295 (line in Coconut source)
                    _coconut_match_set_name_ahead = _coconut_sentinel  #295 (line in Coconut source)
                    if (_coconut_match_temp_53) and (_coconut.isinstance(_coconut_case_match_to_0, _LookAhead)):  #295 (line in Coconut source)
                        if TYPE_CHECKING:  #295 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_case_match_to_0  #295 (line in Coconut source)
                        else:  #295 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #295 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_54) >= 1:  #295 (line in Coconut source)
                            _coconut_match_set_name_ahead = _coconut_match_temp_54[0]  #295 (line in Coconut source)
                            _coconut_match_temp_55 = (_coconut.len(_coconut_match_temp_54) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_54) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_54[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_54) == 1  #295 (line in Coconut source)
                            if _coconut_match_temp_55:  #295 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #295 (line in Coconut source)
                    if _coconut_case_match_check_0:  #295 (line in Coconut source)
                        if _coconut_match_set_name_ahead is not _coconut_sentinel:  #295 (line in Coconut source)
                            ahead = _coconut_match_set_name_ahead  #295 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #295 (line in Coconut source)
                    if (not _coconut_match_temp_53) and (_coconut.isinstance(_coconut_case_match_to_0, _LookAhead)):  #295 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_self_match(_LookAhead, _coconut_case_match_to_0)  # type: _coconut.bool  #295 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #295 (line in Coconut source)
                    if _coconut_case_match_check_0:  #295 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #295 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #295 (line in Coconut source)
                            _coconut_match_set_name_ahead = _coconut_sentinel  #295 (line in Coconut source)
                            if _coconut_match_temp_56:  #295 (line in Coconut source)
                                _coconut_match_set_name_ahead = _coconut_case_match_to_0  #295 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #295 (line in Coconut source)
                            if _coconut_case_match_check_0:  #295 (line in Coconut source)
                                if _coconut_match_set_name_ahead is not _coconut_sentinel:  #295 (line in Coconut source)
                                    ahead = _coconut_match_set_name_ahead  #295 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #295 (line in Coconut source)
                            _coconut_match_set_name_ahead = _coconut_sentinel  #295 (line in Coconut source)
                            if not _coconut_match_temp_56:  #295 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut.getattr(_LookAhead, '__match_args__', ())  # type: _coconut.typing.Any  #295 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_57, _coconut.tuple):  #295 (line in Coconut source)
                                    raise _coconut.TypeError("_LookAhead.__match_args__ must be a tuple")  #295 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_57) < 1:  #295 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_LookAhead' only supports %s)" % (_coconut.len(_coconut_match_temp_57),))  #295 (line in Coconut source)
                                _coconut_match_temp_58 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_57[0], _coconut_sentinel)  #295 (line in Coconut source)
                                if _coconut_match_temp_58 is not _coconut_sentinel:  #295 (line in Coconut source)
                                    _coconut_match_set_name_ahead = _coconut_match_temp_58  #295 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #295 (line in Coconut source)
                            if _coconut_case_match_check_0:  #295 (line in Coconut source)
                                if _coconut_match_set_name_ahead is not _coconut_sentinel:  #295 (line in Coconut source)
                                    ahead = _coconut_match_set_name_ahead  #295 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #295 (line in Coconut source)
                try:  #296 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #296 (line in Coconut source)
                except _coconut.NameError:  #296 (line in Coconut source)
                    _coconut_tre_check_0 = False  #296 (line in Coconut source)
                if _coconut_tre_check_0:  #296 (line in Coconut source)
                    (node, ctx, idx, user, stack,) = (ahead, ctx, idx, user, (_LookAheadK(idx, user), stack),)  #296 (line in Coconut source)
                    continue  #296 (line in Coconut source)
                else:  #296 (line in Coconut source)
                    return _coconut_tail_call(_parse, ahead, ctx, idx, user, (_LookAheadK(idx, user), stack))  #296 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #297 (line in Coconut source)
            if TYPE_CHECKING:  #297 (line in Coconut source)
                repeated = _coconut_sentinel  #297 (line in Coconut source)
            _coconut_match_temp_59 = _Many  #297 (line in Coconut source)
            _coconut_match_temp_60 = _coconut.getattr(_coconut_match_temp_59, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_59)  #297 (line in Coconut source)
            _coconut_case_match_check_0 = True  #297 (line in Coconut source)
            if _coconut_case_match_check_0:  #297 (line in Coconut source)
                _coconut_case_match_check_0 = False  #297 (line in Coconut source)
                if not _coconut_case_match_check_0:  #297 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_sentinel  #297 (line in Coconut source)
                    if (_coconut_match_temp_60) and (_coconut.isinstance(_coconut_case_match_to_0, _Many)):  #297 (line in Coconut source)
                        if TYPE_CHECKING:  #297 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_case_match_to_0  #297 (line in Coconut source)
                        else:  #297 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #297 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_61) >= 1:  #297 (line in Coconut source)
                            _coconut_match_set_name_repeated = _coconut_match_temp_61[0]  #297 (line in Coconut source)
                            _coconut_match_temp_62 = (_coconut.len(_coconut_match_temp_61) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_61) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_61[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_61) == 1  #297 (line in Coconut source)
                            if _coconut_match_temp_62:  #297 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #297 (line in Coconut source)
                    if _coconut_case_match_check_0:  #297 (line in Coconut source)
                        if _coconut_match_set_name_repeated is not _coconut_sentinel:  #297 (line in Coconut source)
                            repeated = _coconut_match_set_name_repeated  #297 (line in Coconut source)

                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #297 (line in Coconut source)
                    if (not _coconut_match_temp_60) and (_coconut.isinstance(_coconut_case_match_to_0, _Many)):  #297 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_self_match(_Many, _coconut_case_match_to_0)  # type: _coconut.bool  #297 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #297 (line in Coconut source)
                    if _coconut_case_match_check_0:  #297 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #297 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #297 (line in Coconut source)
                            _coconut_match_set_name_repeated = _coconut_sentinel  #297 (line in Coconut source)
                            if _coconut_match_temp_63:  #297 (line in Coconut source)
                                _coconut_match_set_name_repeated = _coconut_case_match_to_0  #297 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #297 (line in Coconut source)
                            if _coconut_case_match_check_0:  #297 (line in Coconut source)
                                if _coconut_match_set_name_repeated is not _coconut_sentinel:  #297 (line in Coconut source)
                                    repeated = _coconut_match_set_name_repeated  #297 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #297 (line in Coconut source)
                            _coconut_match_set_name_repeated = _coconut_sentinel  #297 (line in Coconut source)
                            if not _coconut_match_temp_63:  #297 (line in Coconut source)
                                _coconut_match_temp_64 = _coconut.getattr(_Many, '__match_args__', ())  # type: _coconut.typing.Any  #297 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_64, _coconut.tuple):  #297 (line in Coconut source)
                                    raise _coconut.TypeError("_Many.__match_args__ must be a tuple")  #297 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_64) < 1:  #297 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Many' only supports %s)" % (_coconut.len(_coconut_match_temp_64),))  #297 (line in Coconut source)
                                _coconut_match_temp_65 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_64[0], _coconut_sentinel)  #297 (line in Coconut source)
                                if _coconut_match_temp_65 is not _coconut_sentinel:  #297 (line in Coconut source)
                                    _coconut_match_set_name_repeated = _coconut_match_temp_65  #297 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #297 (line in Coconut source)
                            if _coconut_case_match_check_0:  #297 (line in Coconut source)
                                if _coconut_match_set_name_repeated is not _coconut_sentinel:  #297 (line in Coconut source)
                                    repeated = _coconut_match_set_name_repeated  #297 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #297 (line in Coconut source)
                try:  #298 (line in Coconut source)
                    _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #298 (line in Coconut source)
                except _coconut.NameError:  #298 (line in Coconut source)
                    _coconut_tre_check_0 = False  #298 (line in Coconut source)
                if _coconut_tre_check_0:  #298 (line in Coconut source)
                    (node, ctx, idx, user, stack,) = (repeated, ctx, idx, user, (_ManyK(repeated, (), idx, user), stack),)  #298 (line in Coconut source)
                    continue  #298 (line in Coconut source)
                else:  #298 (line in Coconut source)
                    return _coconut_tail_call(_parse, repeated, ctx, idx, user, (_ManyK(repeated, (), idx, user), stack))  #298 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Prim):  #280 (line in Coconut source)
                    _coconut.match_already_handled()  #280 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Pure):  #280 (line in Coconut source)
                    _coconut.match_already_handled()  #280 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Lazy):  #280 (line in Coconut source)
                    _coconut.match_already_handled()  #280 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #280 (line in Coconut source)
                    _coconut.match_already_handled()  #280 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #280 (line in Coconut source)
                    _coconut.match_already_handled()  #280 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Try):  #280 (line in Coconut source)
                    _coconut.match_already_handled()  #280 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Label):  #280 (line in Coconut source)
                    _coconut.match_already_handled()  #280 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _LookAhead):  #280 (line in Coconut source)
                    _coconut.match_already_handled()  #280 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _Many):  #280 (line in Coconut source)
                    _coconut.match_already_handled()  #280 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #280 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #280 (line in Coconut source)

        raise TypeError("not a parser: {_coconut_format_0!r}".format(_coconut_format_0=(node)))  #299 (line in Coconut source)
        return None  #279 (line in Coconut source)


_coconut_recursive_func_0 = _parse  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #279 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _reply(reply: _Reply, ctx: _Ctx, stack: _Stack) -> _Reply:  #302 (line in Coconut source)
    if not stack:  #303 (line in Coconut source)
        return reply  #304 (line in Coconut source)
    frame, above = stack  #305 (line in Coconut source)
    if (isinstance)(reply, _Ok):  #306 (line in Coconut source)
        return _coconut_tail_call(_on_ok, frame, reply, ctx, above)  #307 (line in Coconut source)
    return _coconut_tail_call(_on_error, frame, T.cast(_Error, reply), ctx, above)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reply)  #302 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _on_ok(frame: _Frame, ok: _Ok, ctx: _Ctx, above: _Stack) -> _Reply:  #311 (line in Coconut source)
    _coconut_case_match_to_1 = frame  #312 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #313 (line in Coconut source)
    if TYPE_CHECKING:  #313 (line in Coconut source)
        func = _coconut_sentinel  #313 (line in Coconut source)
        bind_start = _coconut_sentinel  #313 (line in Coconut source)
    _coconut_match_temp_66 = _BindK  #313 (line in Coconut source)
    _coconut_match_temp_67 = _coconut.getattr(_coconut_match_temp_66, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_66)  #313 (line in Coconut source)
    _coconut_case_match_check_1 = True  #313 (line in Coconut source)
    if _coconut_case_match_check_1:  #313 (line in Coconut source)
        _coconut_case_match_check_1 = False  #313 (line in Coconut source)
        if not _coconut_case_match_check_1:  #313 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #313 (line in Coconut source)
            _coconut_match_set_name_bind_start = _coconut_sentinel  #313 (line in Coconut source)
            if (_coconut_match_temp_67) and (_coconut.isinstance(_coconut_case_match_to_1, _BindK)):  #313 (line in Coconut source)
                if TYPE_CHECKING:  #313 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_case_match_to_1  #313 (line in Coconut source)
                else:  #313 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #313 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_68) >= 2:  #313 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_68[0]  #313 (line in Coconut source)
                    _coconut_match_set_name_bind_start = _coconut_match_temp_68[1]  #313 (line in Coconut source)
                    _coconut_match_temp_69 = (_coconut.len(_coconut_match_temp_68) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_68) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_68[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_68) == 2  #313 (line in Coconut source)
                    if _coconut_match_temp_69:  #313 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #313 (line in Coconut source)
            if _coconut_case_match_check_1:  #313 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #313 (line in Coconut source)
                    func = _coconut_match_set_name_func  #313 (line in Coconut source)
                if _coconut_match_set_name_bind_start is not _coconut_sentinel:  #313 (line in Coconut source)
                    bind_start = _coconut_match_set_name_bind_start  #313 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #313 (line in Coconut source)
            if (not _coconut_match_temp_67) and (_coconut.isinstance(_coconut_case_match_to_1, _BindK)):  #313 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_self_match(_BindK, _coconut_case_match_to_1)  # type: _coconut.bool  #313 (line in Coconut source)
                _coconut_case_match_check_1 = True  #313 (line in Coconut source)
            if _coconut_case_match_check_1:  #313 (line in Coconut source)
                _coconut_case_match_check_1 = False  #313 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #313 (line in Coconut source)
                    if _coconut_match_temp_70:  #313 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_BindK' only supports 1)")  #313 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #313 (line in Coconut source)

                if not _coconut_case_match_check_1:  #313 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #313 (line in Coconut source)
                    _coconut_match_set_name_bind_start = _coconut_sentinel  #313 (line in Coconut source)
                    if not _coconut_match_temp_70:  #313 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut.getattr(_BindK, '__match_args__', ())  # type: _coconut.typing.Any  #313 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_71, _coconut.tuple):  #313 (line in Coconut source)
                            raise _coconut.TypeError("_BindK.__match_args__ must be a tuple")  #313 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_71) < 2:  #313 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_BindK' only supports %s)" % (_coconut.len(_coconut_match_temp_71),))  #313 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_71[0], _coconut_sentinel)  #313 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_71[1], _coconut_sentinel)  #313 (line in Coconut source)
                        if (_coconut_match_temp_72 is not _coconut_sentinel) and (_coconut_match_temp_73 is not _coconut_sentinel):  #313 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_72  #313 (line in Coconut source)
                            _coconut_match_set_name_bind_start = _coconut_match_temp_73  #313 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #313 (line in Coconut source)
                    if _coconut_case_match_check_1:  #313 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #313 (line in Coconut source)
                            func = _coconut_match_set_name_func  #313 (line in Coconut source)
                        if _coconut_match_set_name_bind_start is not _coconut_sentinel:  #313 (line in Coconut source)
                            bind_start = _coconut_match_set_name_bind_start  #313 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #313 (line in Coconut source)
        return _coconut_tail_call(_parse, asParsec(func(ok.value)), ctx, ok.index, ok.user, (_ThenK(bind_start, ok.index, ok.err), above))  #314 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #317 (line in Coconut source)
        if TYPE_CHECKING:  #317 (line in Coconut source)
            mid = _coconut_sentinel  #317 (line in Coconut source)
            first_err = _coconut_sentinel  #317 (line in Coconut source)
        _coconut_match_temp_74 = _ThenK  #317 (line in Coconut source)
        _coconut_match_temp_75 = _coconut.getattr(_coconut_match_temp_74, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_74)  #317 (line in Coconut source)
        _coconut_case_match_check_1 = True  #317 (line in Coconut source)
        if _coconut_case_match_check_1:  #317 (line in Coconut source)
            _coconut_case_match_check_1 = False  #317 (line in Coconut source)
            if not _coconut_case_match_check_1:  #317 (line in Coconut source)
                _coconut_match_set_name_mid = _coconut_sentinel  #317 (line in Coconut source)
                _coconut_match_set_name_first_err = _coconut_sentinel  #317 (line in Coconut source)
                if (_coconut_match_temp_75) and (_coconut.isinstance(_coconut_case_match_to_1, _ThenK)):  #317 (line in Coconut source)
                    if TYPE_CHECKING:  #317 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_case_match_to_1  #317 (line in Coconut source)
                    else:  #317 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #317 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_76) >= 3:  #317 (line in Coconut source)
                        _coconut_match_set_name_mid = _coconut_match_temp_76[1]  #317 (line in Coconut source)
                        _coconut_match_set_name_first_err = _coconut_match_temp_76[2]  #317 (line in Coconut source)
                        _coconut_match_temp_77 = (_coconut.len(_coconut_match_temp_76) <= 3 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 3 else _coconut.len(_coconut_match_temp_76) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_76[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(3, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_76) == 3  #317 (line in Coconut source)
                        if _coconut_match_temp_77:  #317 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #317 (line in Coconut source)
                if _coconut_case_match_check_1:  #317 (line in Coconut source)
                    if _coconut_match_set_name_mid is not _coconut_sentinel:  #317 (line in Coconut source)
                        mid = _coconut_match_set_name_mid  #317 (line in Coconut source)
                    if _coconut_match_set_name_first_err is not _coconut_sentinel:  #317 (line in Coconut source)
                        first_err = _coconut_match_set_name_first_err  #317 (line in Coconut source)
# an empty ok after p keeps p's error (for its "expecting"s)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #317 (line in Coconut source)
                if (not _coconut_match_temp_75) and (_coconut.isinstance(_coconut_case_match_to_1, _ThenK)):  #317 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_self_match(_ThenK, _coconut_case_match_to_1)  # type: _coconut.bool  #317 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #317 (line in Coconut source)
                if _coconut_case_match_check_1:  #317 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #317 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #317 (line in Coconut source)
                        if _coconut_match_temp_78:  #317 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_ThenK' only supports 1)")  #317 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #317 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #317 (line in Coconut source)
                        _coconut_match_set_name_mid = _coconut_sentinel  #317 (line in Coconut source)
                        _coconut_match_set_name_first_err = _coconut_sentinel  #317 (line in Coconut source)
                        if not _coconut_match_temp_78:  #317 (line in Coconut source)
                            _coconut_match_temp_79 = _coconut.getattr(_ThenK, '__match_args__', ())  # type: _coconut.typing.Any  #317 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_79, _coconut.tuple):  #317 (line in Coconut source)
                                raise _coconut.TypeError("_ThenK.__match_args__ must be a tuple")  #317 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_79) < 3:  #317 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_ThenK' only supports %s)" % (_coconut.len(_coconut_match_temp_79),))  #317 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_79[0], _coconut_sentinel)  #317 (line in Coconut source)
                            _coconut_match_temp_81 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_79[1], _coconut_sentinel)  #317 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_79[2], _coconut_sentinel)  #317 (line in Coconut source)
                            if (_coconut_match_temp_80 is not _coconut_sentinel) and (_coconut_match_temp_81 is not _coconut_sentinel) and (_coconut_match_temp_82 is not _coconut_sentinel):  #317 (line in Coconut source)
                                _coconut_match_set_name_mid = _coconut_match_temp_81  #317 (line in Coconut source)
                                _coconut_match_set_name_first_err = _coconut_match_temp_82  #317 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #317 (line in Coconut source)
                        if _coconut_case_match_check_1:  #317 (line in Coconut source)
                            if _coconut_match_set_name_mid is not _coconut_sentinel:  #317 (line in Coconut source)
                                mid = _coconut_match_set_name_mid  #317 (line in Coconut source)
                            if _coconut_match_set_name_first_err is not _coconut_sentinel:  #317 (line in Coconut source)
                                first_err = _coconut_match_set_name_first_err  #317 (line in Coconut source)




        if _coconut_case_match_check_1 and not (ok.index == mid):  #317 (line in Coconut source)
            _coconut_case_match_check_1 = False  #317 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                assert ok.index == mid  #317 (line in Coconut source)
            return _coconut_tail_call(_reply, ok._replace(err=_merge(first_err, ok.err)), ctx, above)  #319 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #320 (line in Coconut source)
        if TYPE_CHECKING:  #320 (line in Coconut source)
            start = _coconut_sentinel  #320 (line in Coconut source)
            left_err = _coconut_sentinel  #320 (line in Coconut source)
        _coconut_match_temp_83 = _OrElseK  #320 (line in Coconut source)
        _coconut_match_temp_84 = _coconut.getattr(_coconut_match_temp_83, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_83, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_83)  #320 (line in Coconut source)
        _coconut_case_match_check_1 = True  #320 (line in Coconut source)
        if _coconut_case_match_check_1:  #320 (line in Coconut source)
            _coconut_case_match_check_1 = False  #320 (line in Coconut source)
            if not _coconut_case_match_check_1:  #320 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #320 (line in Coconut source)
                _coconut_match_set_name_left_err = _coconut_sentinel  #320 (line in Coconut source)
                if (_coconut_match_temp_84) and (_coconut.isinstance(_coconut_case_match_to_1, _OrElseK)):  #320 (line in Coconut source)
                    if TYPE_CHECKING:  #320 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_case_match_to_1  #320 (line in Coconut source)
                    else:  #320 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #320 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_85) >= 2:  #320 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_85[0]  #320 (line in Coconut source)
                        _coconut_match_set_name_left_err = _coconut_match_temp_85[1]  #320 (line in Coconut source)
                        _coconut_match_temp_86 = (_coconut.len(_coconut_match_temp_85) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_85) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_85[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_85) == 2  #320 (line in Coconut source)
                        if _coconut_match_temp_86:  #320 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #320 (line in Coconut source)
                if _coconut_case_match_check_1:  #320 (line in Coconut source)
                    if _coconut_match_set_name_start is not _coconut_sentinel:  #320 (line in Coconut source)
                        start = _coconut_match_set_name_start  #320 (line in Coconut source)
                    if _coconut_match_set_name_left_err is not _coconut_sentinel:  #320 (line in Coconut source)
                        left_err = _coconut_match_set_name_left_err  #320 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #320 (line in Coconut source)
                if (not _coconut_match_temp_84) and (_coconut.isinstance(_coconut_case_match_to_1, _OrElseK)):  #320 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_self_match(_OrElseK, _coconut_case_match_to_1)  # type: _coconut.bool  #320 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #320 (line in Coconut source)
                if _coconut_case_match_check_1:  #320 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #320 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #320 (line in Coconut source)
                        if _coconut_match_temp_87:  #320 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_OrElseK' only supports 1)")  #320 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #320 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #320 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_sentinel  #320 (line in Coconut source)
                        _coconut_match_set_name_left_err = _coconut_sentinel  #320 (line in Coconut source)
                        if not _coconut_match_temp_87:  #320 (line in Coconut source)
                            _coconut_match_temp_88 = _coconut.getattr(_OrElseK, '__match_args__', ())  # type: _coconut.typing.Any  #320 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_88, _coconut.tuple):  #320 (line in Coconut source)
                                raise _coconut.TypeError("_OrElseK.__match_args__ must be a tuple")  #320 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_88) < 2:  #320 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_OrElseK' only supports %s)" % (_coconut.len(_coconut_match_temp_88),))  #320 (line in Coconut source)
                            _coconut_match_temp_89 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_88[0], _coconut_sentinel)  #320 (line in Coconut source)
                            _coconut_match_temp_90 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_88[1], _coconut_sentinel)  #320 (line in Coconut source)
                            if (_coconut_match_temp_89 is not _coconut_sentinel) and (_coconut_match_temp_90 is not _coconut_sentinel):  #320 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_89  #320 (line in Coconut source)
                                _coconut_match_set_name_left_err = _coconut_match_temp_90  #320 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #320 (line in Coconut source)
                        if _coconut_case_match_check_1:  #320 (line in Coconut source)
                            if _coconut_match_set_name_start is not _coconut_sentinel:  #320 (line in Coconut source)
                                start = _coconut_match_set_name_start  #320 (line in Coconut source)
                            if _coconut_match_set_name_left_err is not _coconut_sentinel:  #320 (line in Coconut source)
                                left_err = _coconut_match_set_name_left_err  #320 (line in Coconut source)




        if _coconut_case_match_check_1 and not (ok.index == start):  #320 (line in Coconut source)
            _coconut_case_match_check_1 = False  #320 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #320 (line in Coconut source)
            if TYPE_CHECKING:  #320 (line in Coconut source)
                assert ok.index == start  #320 (line in Coconut source)
            return _coconut_tail_call(_reply, ok._replace(err=_merge(left_err, ok.err)), ctx, above)  #321 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #322 (line in Coconut source)
        if TYPE_CHECKING:  #322 (line in Coconut source)
            labels = _coconut_sentinel  #322 (line in Coconut source)
            label_start = _coconut_sentinel  #322 (line in Coconut source)
        _coconut_match_temp_91 = _LabelK  #322 (line in Coconut source)
        _coconut_match_temp_92 = _coconut.getattr(_coconut_match_temp_91, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_91, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_91)  #322 (line in Coconut source)
        _coconut_case_match_check_1 = True  #322 (line in Coconut source)
        if _coconut_case_match_check_1:  #322 (line in Coconut source)
            _coconut_case_match_check_1 = False  #322 (line in Coconut source)
            if not _coconut_case_match_check_1:  #322 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #322 (line in Coconut source)
                _coconut_match_set_name_label_start = _coconut_sentinel  #322 (line in Coconut source)
                if (_coconut_match_temp_92) and (_coconut.isinstance(_coconut_case_match_to_1, _LabelK)):  #322 (line in Coconut source)
                    if TYPE_CHECKING:  #322 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_case_match_to_1  #322 (line in Coconut source)
                    else:  #322 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #322 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_93) >= 2:  #322 (line in Coconut source)
                        _coconut_match_set_name_labels = _coconut_match_temp_93[0]  #322 (line in Coconut source)
                        _coconut_match_set_name_label_start = _coconut_match_temp_93[1]  #322 (line in Coconut source)
                        _coconut_match_temp_94 = (_coconut.len(_coconut_match_temp_93) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_93) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_93[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_93) == 2  #322 (line in Coconut source)
                        if _coconut_match_temp_94:  #322 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #322 (line in Coconut source)
                if _coconut_case_match_check_1:  #322 (line in Coconut source)
                    if _coconut_match_set_name_labels is not _coconut_sentinel:  #322 (line in Coconut source)
                        labels = _coconut_match_set_name_labels  #322 (line in Coconut source)
                    if _coconut_match_set_name_label_start is not _coconut_sentinel:  #322 (line in Coconut source)
                        label_start = _coconut_match_set_name_label_start  #322 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #322 (line in Coconut source)
                if (not _coconut_match_temp_92) and (_coconut.isinstance(_coconut_case_match_to_1, _LabelK)):  #322 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_self_match(_LabelK, _coconut_case_match_to_1)  # type: _coconut.bool  #322 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #322 (line in Coconut source)
                if _coconut_case_match_check_1:  #322 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #322 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #322 (line in Coconut source)
                        if _coconut_match_temp_95:  #322 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LabelK' only supports 1)")  #322 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #322 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #322 (line in Coconut source)
                        _coconut_match_set_name_labels = _coconut_sentinel  #322 (line in Coconut source)
                        _coconut_match_set_name_label_start = _coconut_sentinel  #322 (line in Coconut source)
                        if not _coconut_match_temp_95:  #322 (line in Coconut source)
                            _coconut_match_temp_96 = _coconut.getattr(_LabelK, '__match_args__', ())  # type: _coconut.typing.Any  #322 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_96, _coconut.tuple):  #322 (line in Coconut source)
                                raise _coconut.TypeError("_LabelK.__match_args__ must be a tuple")  #322 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_96) < 2:  #322 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LabelK' only supports %s)" % (_coconut.len(_coconut_match_temp_96),))  #322 (line in Coconut source)
                            _coconut_match_temp_97 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_96[0], _coconut_sentinel)  #322 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_96[1], _coconut_sentinel)  #322 (line in Coconut source)
                            if (_coconut_match_temp_97 is not _coconut_sentinel) and (_coconut_match_temp_98 is not _coconut_sentinel):  #322 (line in Coconut source)
                                _coconut_match_set_name_labels = _coconut_match_temp_97  #322 (line in Coconut source)
                                _coconut_match_set_name_label_start = _coconut_match_temp_98  #322 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #322 (line in Coconut source)
                        if _coconut_case_match_check_1:  #322 (line in Coconut source)
                            if _coconut_match_set_name_labels is not _coconut_sentinel:  #322 (line in Coconut source)
                                labels = _coconut_match_set_name_labels  #322 (line in Coconut source)
                            if _coconut_match_set_name_label_start is not _coconut_sentinel:  #322 (line in Coconut source)
                                label_start = _coconut_match_set_name_label_start  #322 (line in Coconut source)




        if _coconut_case_match_check_1 and not (ok.index == label_start and ok.err.messages):  #322 (line in Coconut source)
            _coconut_case_match_check_1 = False  #322 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #322 (line in Coconut source)
            if TYPE_CHECKING:  #322 (line in Coconut source)
                assert ok.index == label_start and ok.err.messages  #322 (line in Coconut source)
            return _coconut_tail_call(_reply, ok._replace(err=_set_expect(ok.err, labels)), ctx, above)  #323 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #324 (line in Coconut source)
        if TYPE_CHECKING:  #324 (line in Coconut source)
            ahead_start = _coconut_sentinel  #324 (line in Coconut source)
            ahead_user = _coconut_sentinel  #324 (line in Coconut source)
        _coconut_match_temp_99 = _LookAheadK  #324 (line in Coconut source)
        _coconut_match_temp_100 = _coconut.getattr(_coconut_match_temp_99, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_99, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_99)  #324 (line in Coconut source)
        _coconut_case_match_check_1 = True  #324 (line in Coconut source)
        if _coconut_case_match_check_1:  #324 (line in Coconut source)
            _coconut_case_match_check_1 = False  #324 (line in Coconut source)
            if not _coconut_case_match_check_1:  #324 (line in Coconut source)
                _coconut_match_set_name_ahead_start = _coconut_sentinel  #324 (line in Coconut source)
                _coconut_match_set_name_ahead_user = _coconut_sentinel  #324 (line in Coconut source)
                if (_coconut_match_temp_100) and (_coconut.isinstance(_coconut_case_match_to_1, _LookAheadK)):  #324 (line in Coconut source)
                    if TYPE_CHECKING:  #324 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_case_match_to_1  #324 (line in Coconut source)
                    else:  #324 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #324 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_101) >= 2:  #324 (line in Coconut source)
                        _coconut_match_set_name_ahead_start = _coconut_match_temp_101[0]  #324 (line in Coconut source)
                        _coconut_match_set_name_ahead_user = _coconut_match_temp_101[1]  #324 (line in Coconut source)
                        _coconut_match_temp_102 = (_coconut.len(_coconut_match_temp_101) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_101) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_101[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_101) == 2  #324 (line in Coconut source)
                        if _coconut_match_temp_102:  #324 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #324 (line in Coconut source)
                if _coconut_case_match_check_1:  #324 (line in Coconut source)
                    if _coconut_match_set_name_ahead_start is not _coconut_sentinel:  #324 (line in Coconut source)
                        ahead_start = _coconut_match_set_name_ahead_start  #324 (line in Coconut source)
                    if _coconut_match_set_name_ahead_user is not _coconut_sentinel:  #324 (line in Coconut source)
                        ahead_user = _coconut_match_set_name_ahead_user  #324 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #324 (line in Coconut source)
                if (not _coconut_match_temp_100) and (_coconut.isinstance(_coconut_case_match_to_1, _LookAheadK)):  #324 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_self_match(_LookAheadK, _coconut_case_match_to_1)  # type: _coconut.bool  #324 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #324 (line in Coconut source)
                if _coconut_case_match_check_1:  #324 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #324 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #324 (line in Coconut source)
                        if _coconut_match_temp_103:  #324 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LookAheadK' only supports 1)")  #324 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #324 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #324 (line in Coconut source)
                        _coconut_match_set_name_ahead_start = _coconut_sentinel  #324 (line in Coconut source)
                        _coconut_match_set_name_ahead_user = _coconut_sentinel  #324 (line in Coconut source)
                        if not _coconut_match_temp_103:  #324 (line in Coconut source)
                            _coconut_match_temp_104 = _coconut.getattr(_LookAheadK, '__match_args__', ())  # type: _coconut.typing.Any  #324 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_104, _coconut.tuple):  #324 (line in Coconut source)
                                raise _coconut.TypeError("_LookAheadK.__match_args__ must be a tuple")  #324 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_104) < 2:  #324 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LookAheadK' only supports %s)" % (_coconut.len(_coconut_match_temp_104),))  #324 (line in Coconut source)
                            _coconut_match_temp_105 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_104[0], _coconut_sentinel)  #324 (line in Coconut source)
                            _coconut_match_temp_106 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_104[1], _coconut_sentinel)  #324 (line in Coconut source)
                            if (_coconut_match_temp_105 is not _coconut_sentinel) and (_coconut_match_temp_106 is not _coconut_sentinel):  #324 (line in Coconut source)
                                _coconut_match_set_name_ahead_start = _coconut_match_temp_105  #324 (line in Coconut source)
                                _coconut_match_set_name_ahead_user = _coconut_match_temp_106  #324 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #324 (line in Coconut source)
                        if _coconut_case_match_check_1:  #324 (line in Coconut source)
                            if _coconut_match_set_name_ahead_start is not _coconut_sentinel:  #324 (line in Coconut source)
                                ahead_start = _coconut_match_set_name_ahead_start  #324 (line in Coconut source)
                            if _coconut_match_set_name_ahead_user is not _coconut_sentinel:  #324 (line in Coconut source)
                                ahead_user = _coconut_match_set_name_ahead_user  #324 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #324 (line in Coconut source)
            return _coconut_tail_call(_reply, _Ok(ok.value, ahead_start, ahead_user, _unknown(ahead_start)), ctx, above)  #325 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #326 (line in Coconut source)
        if TYPE_CHECKING:  #326 (line in Coconut source)
            repeated = _coconut_sentinel  #326 (line in Coconut source)
            items = _coconut_sentinel  #326 (line in Coconut source)
            iter_start = _coconut_sentinel  #326 (line in Coconut source)
        _coconut_match_temp_107 = _ManyK  #326 (line in Coconut source)
        _coconut_match_temp_108 = _coconut.getattr(_coconut_match_temp_107, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_107)  #326 (line in Coconut source)
        _coconut_case_match_check_1 = True  #326 (line in Coconut source)
        if _coconut_case_match_check_1:  #326 (line in Coconut source)
            _coconut_case_match_check_1 = False  #326 (line in Coconut source)
            if not _coconut_case_match_check_1:  #326 (line in Coconut source)
                _coconut_match_set_name_repeated = _coconut_sentinel  #326 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #326 (line in Coconut source)
                _coconut_match_set_name_iter_start = _coconut_sentinel  #326 (line in Coconut source)
                if (_coconut_match_temp_108) and (_coconut.isinstance(_coconut_case_match_to_1, _ManyK)):  #326 (line in Coconut source)
                    if TYPE_CHECKING:  #326 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_case_match_to_1  #326 (line in Coconut source)
                    else:  #326 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #326 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_109) >= 4:  #326 (line in Coconut source)
                        _coconut_match_set_name_repeated = _coconut_match_temp_109[0]  #326 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_109[1]  #326 (line in Coconut source)
                        _coconut_match_set_name_iter_start = _coconut_match_temp_109[2]  #326 (line in Coconut source)
                        _coconut_match_temp_110 = (_coconut.len(_coconut_match_temp_109) <= 4 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 4 else _coconut.len(_coconut_match_temp_109) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_109[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(4, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_109) == 4  #326 (line in Coconut source)
                        if _coconut_match_temp_110:  #326 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #326 (line in Coconut source)
                if _coconut_case_match_check_1:  #326 (line in Coconut source)
                    if _coconut_match_set_name_repeated is not _coconut_sentinel:  #326 (line in Coconut source)
                        repeated = _coconut_match_set_name_repeated  #326 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #326 (line in Coconut source)
                        items = _coconut_match_set_name_items  #326 (line in Coconut source)
                    if _coconut_match_set_name_iter_start is not _coconut_sentinel:  #326 (line in Coconut source)
                        iter_start = _coconut_match_set_name_iter_start  #326 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #326 (line in Coconut source)
                if (not _coconut_match_temp_108) and (_coconut.isinstance(_coconut_case_match_to_1, _ManyK)):  #326 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_self_match(_ManyK, _coconut_case_match_to_1)  # type: _coconut.bool  #326 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #326 (line in Coconut source)
                if _coconut_case_match_check_1:  #326 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #326 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #326 (line in Coconut source)
                        if _coconut_match_temp_111:  #326 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_ManyK' only supports 1)")  #326 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #326 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #326 (line in Coconut source)
                        _coconut_match_set_name_repeated = _coconut_sentinel  #326 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #326 (line in Coconut source)
                        _coconut_match_set_name_iter_start = _coconut_sentinel  #326 (line in Coconut source)
                        if not _coconut_match_temp_111:  #326 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut.getattr(_ManyK, '__match_args__', ())  # type: _coconut.typing.Any  #326 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_112, _coconut.tuple):  #326 (line in Coconut source)
                                raise _coconut.TypeError("_ManyK.__match_args__ must be a tuple")  #326 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_112) < 4:  #326 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_ManyK' only supports %s)" % (_coconut.len(_coconut_match_temp_112),))  #326 (line in Coconut source)
                            _coconut_match_temp_113 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_112[0], _coconut_sentinel)  #326 (line in Coconut source)
                            _coconut_match_temp_114 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_112[1], _coconut_sentinel)  #326 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_112[2], _coconut_sentinel)  #326 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_112[3], _coconut_sentinel)  #326 (line in Coconut source)
                            if (_coconut_match_temp_113 is not _coconut_sentinel) and (_coconut_match_temp_114 is not _coconut_sentinel) and (_coconut_match_temp_115 is not _coconut_sentinel) and (_coconut_match_temp_116 is not _coconut_sentinel):  #326 (line in Coconut source)
                                _coconut_match_set_name_repeated = _coconut_match_temp_113  #326 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_114  #326 (line in Coconut source)
                                _coconut_match_set_name_iter_start = _coconut_match_temp_115  #326 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #326 (line in Coconut source)
                        if _coconut_case_match_check_1:  #326 (line in Coconut source)
                            if _coconut_match_set_name_repeated is not _coconut_sentinel:  #326 (line in Coconut source)
                                repeated = _coconut_match_set_name_repeated  #326 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #326 (line in Coconut source)
                                items = _coconut_match_set_name_items  #326 (line in Coconut source)
                            if _coconut_match_set_name_iter_start is not _coconut_sentinel:  #326 (line in Coconut source)
                                iter_start = _coconut_match_set_name_iter_start  #326 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #326 (line in Coconut source)
            if ok.index == iter_start:  #327 (line in Coconut source)
                raise ValueError("Text.ParserCombinators.Parsec.Prim.many: combinator 'many' is applied to a parser that accepts an empty string.")  #328 (line in Coconut source)
            return _coconut_tail_call(_parse, repeated, ctx, ok.index, ok.user, (_ManyK(repeated, (ok.value, items), ok.index, ok.user), above))  #331 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #334 (line in Coconut source)
        pass  #335 (line in Coconut source)
# the other frames pass a successful reply through unchanged
    return _coconut_tail_call(_reply, ok, ctx, above)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_ok)  #311 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def _on_error(frame: _Frame, error: _Error, ctx: _Ctx, above: _Stack) -> _Reply:  #340 (line in Coconut source)
    if error.consumed:  #341 (line in Coconut source)
# only try_ catches an error after input was consumed
        return _coconut_tail_call(_reply, _Error(error.err, False) if (isinstance)(frame, _TryK) else error, ctx, above)  #343 (line in Coconut source)
    _coconut_case_match_to_2 = frame  #344 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #345 (line in Coconut source)
    if TYPE_CHECKING:  #345 (line in Coconut source)
        start = _coconut_sentinel  #345 (line in Coconut source)
        mid = _coconut_sentinel  #345 (line in Coconut source)
        then_err = _coconut_sentinel  #345 (line in Coconut source)
    _coconut_match_temp_117 = _ThenK  #345 (line in Coconut source)
    _coconut_match_temp_118 = _coconut.getattr(_coconut_match_temp_117, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_117, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_117)  #345 (line in Coconut source)
    _coconut_case_match_check_2 = True  #345 (line in Coconut source)
    if _coconut_case_match_check_2:  #345 (line in Coconut source)
        _coconut_case_match_check_2 = False  #345 (line in Coconut source)
        if not _coconut_case_match_check_2:  #345 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #345 (line in Coconut source)
            _coconut_match_set_name_mid = _coconut_sentinel  #345 (line in Coconut source)
            _coconut_match_set_name_then_err = _coconut_sentinel  #345 (line in Coconut source)
            if (_coconut_match_temp_118) and (_coconut.isinstance(_coconut_case_match_to_2, _ThenK)):  #345 (line in Coconut source)
                if TYPE_CHECKING:  #345 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_case_match_to_2  #345 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #345 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_119) >= 3:  #345 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_119[0]  #345 (line in Coconut source)
                    _coconut_match_set_name_mid = _coconut_match_temp_119[1]  #345 (line in Coconut source)
                    _coconut_match_set_name_then_err = _coconut_match_temp_119[2]  #345 (line in Coconut source)
                    _coconut_match_temp_120 = (_coconut.len(_coconut_match_temp_119) <= 3 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 3 else _coconut.len(_coconut_match_temp_119) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_119[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(3, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_119) == 3  #345 (line in Coconut source)
                    if _coconut_match_temp_120:  #345 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #345 (line in Coconut source)
            if _coconut_case_match_check_2:  #345 (line in Coconut source)
                if _coconut_match_set_name_start is not _coconut_sentinel:  #345 (line in Coconut source)
                    start = _coconut_match_set_name_start  #345 (line in Coconut source)
                if _coconut_match_set_name_mid is not _coconut_sentinel:  #345 (line in Coconut source)
                    mid = _coconut_match_set_name_mid  #345 (line in Coconut source)
                if _coconut_match_set_name_then_err is not _coconut_sentinel:  #345 (line in Coconut source)
                    then_err = _coconut_match_set_name_then_err  #345 (line in Coconut source)

        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #345 (line in Coconut source)
            if (not _coconut_match_temp_118) and (_coconut.isinstance(_coconut_case_match_to_2, _ThenK)):  #345 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_self_match(_ThenK, _coconut_case_match_to_2)  # type: _coconut.bool  #345 (line in Coconut source)
                _coconut_case_match_check_2 = True  #345 (line in Coconut source)
            if _coconut_case_match_check_2:  #345 (line in Coconut source)
                _coconut_case_match_check_2 = False  #345 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #345 (line in Coconut source)
                    if _coconut_match_temp_121:  #345 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_ThenK' only supports 1)")  #345 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #345 (line in Coconut source)

                if not _coconut_case_match_check_2:  #345 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_sentinel  #345 (line in Coconut source)
                    _coconut_match_set_name_mid = _coconut_sentinel  #345 (line in Coconut source)
                    _coconut_match_set_name_then_err = _coconut_sentinel  #345 (line in Coconut source)
                    if not _coconut_match_temp_121:  #345 (line in Coconut source)
                        _coconut_match_temp_122 = _coconut.getattr(_ThenK, '__match_args__', ())  # type: _coconut.typing.Any  #345 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_122, _coconut.tuple):  #345 (line in Coconut source)
                            raise _coconut.TypeError("_ThenK.__match_args__ must be a tuple")  #345 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_122) < 3:  #345 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_ThenK' only supports %s)" % (_coconut.len(_coconut_match_temp_122),))  #345 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_122[0], _coconut_sentinel)  #345 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_122[1], _coconut_sentinel)  #345 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_122[2], _coconut_sentinel)  #345 (line in Coconut source)
                        if (_coconut_match_temp_123 is not _coconut_sentinel) and (_coconut_match_temp_124 is not _coconut_sentinel) and (_coconut_match_temp_125 is not _coconut_sentinel):  #345 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_123  #345 (line in Coconut source)
                            _coconut_match_set_name_mid = _coconut_match_temp_124  #345 (line in Coconut source)
                            _coconut_match_set_name_then_err = _coconut_match_temp_125  #345 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #345 (line in Coconut source)
                    if _coconut_case_match_check_2:  #345 (line in Coconut source)
                        if _coconut_match_set_name_start is not _coconut_sentinel:  #345 (line in Coconut source)
                            start = _coconut_match_set_name_start  #345 (line in Coconut source)
                        if _coconut_match_set_name_mid is not _coconut_sentinel:  #345 (line in Coconut source)
                            mid = _coconut_match_set_name_mid  #345 (line in Coconut source)
                        if _coconut_match_set_name_then_err is not _coconut_sentinel:  #345 (line in Coconut source)
                            then_err = _coconut_match_set_name_then_err  #345 (line in Coconut source)




    if _coconut_case_match_check_2 is True:  #345 (line in Coconut source)
        return _coconut_tail_call(_reply, _Error(_merge(then_err, error.err), mid > start), ctx, above)  #346 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #347 (line in Coconut source)
        if TYPE_CHECKING:  #347 (line in Coconut source)
            right = _coconut_sentinel  #347 (line in Coconut source)
            alt_start = _coconut_sentinel  #347 (line in Coconut source)
            alt_user = _coconut_sentinel  #347 (line in Coconut source)
        _coconut_match_temp_126 = _AltK  #347 (line in Coconut source)
        _coconut_match_temp_127 = _coconut.getattr(_coconut_match_temp_126, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_126, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_126)  #347 (line in Coconut source)
        _coconut_case_match_check_2 = True  #347 (line in Coconut source)
        if _coconut_case_match_check_2:  #347 (line in Coconut source)
            _coconut_case_match_check_2 = False  #347 (line in Coconut source)
            if not _coconut_case_match_check_2:  #347 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #347 (line in Coconut source)
                _coconut_match_set_name_alt_start = _coconut_sentinel  #347 (line in Coconut source)
                _coconut_match_set_name_alt_user = _coconut_sentinel  #347 (line in Coconut source)
                if (_coconut_match_temp_127) and (_coconut.isinstance(_coconut_case_match_to_2, _AltK)):  #347 (line in Coconut source)
                    if TYPE_CHECKING:  #347 (line in Coconut source)
                        _coconut_match_temp_128 = _coconut_case_match_to_2  #347 (line in Coconut source)
                    else:  #347 (line in Coconut source)
                        _coconut_match_temp_128 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #347 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_128) >= 3:  #347 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_128[0]  #347 (line in Coconut source)
                        _coconut_match_set_name_alt_start = _coconut_match_temp_128[1]  #347 (line in Coconut source)
                        _coconut_match_set_name_alt_user = _coconut_match_temp_128[2]  #347 (line in Coconut source)
                        _coconut_match_temp_129 = (_coconut.len(_coconut_match_temp_128) <= 3 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 3 else _coconut.len(_coconut_match_temp_128) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_128[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(3, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_128) == 3  #347 (line in Coconut source)
                        if _coconut_match_temp_129:  #347 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #347 (line in Coconut source)
                if _coconut_case_match_check_2:  #347 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #347 (line in Coconut source)
                        right = _coconut_match_set_name_right  #347 (line in Coconut source)
                    if _coconut_match_set_name_alt_start is not _coconut_sentinel:  #347 (line in Coconut source)
                        alt_start = _coconut_match_set_name_alt_start  #347 (line in Coconut source)
                    if _coconut_match_set_name_alt_user is not _coconut_sentinel:  #347 (line in Coconut source)
                        alt_user = _coconut_match_set_name_alt_user  #347 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #347 (line in Coconut source)
                if (not _coconut_match_temp_127) and (_coconut.isinstance(_coconut_case_match_to_2, _AltK)):  #347 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_self_match(_AltK, _coconut_case_match_to_2)  # type: _coconut.bool  #347 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #347 (line in Coconut source)
                if _coconut_case_match_check_2:  #347 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #347 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #347 (line in Coconut source)
                        if _coconut_match_temp_130:  #347 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_AltK' only supports 1)")  #347 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #347 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #347 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #347 (line in Coconut source)
                        _coconut_match_set_name_alt_start = _coconut_sentinel  #347 (line in Coconut source)
                        _coconut_match_set_name_alt_user = _coconut_sentinel  #347 (line in Coconut source)
                        if not _coconut_match_temp_130:  #347 (line in Coconut source)
                            _coconut_match_temp_131 = _coconut.getattr(_AltK, '__match_args__', ())  # type: _coconut.typing.Any  #347 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_131, _coconut.tuple):  #347 (line in Coconut source)
                                raise _coconut.TypeError("_AltK.__match_args__ must be a tuple")  #347 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_131) < 3:  #347 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_AltK' only supports %s)" % (_coconut.len(_coconut_match_temp_131),))  #347 (line in Coconut source)
                            _coconut_match_temp_132 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_131[0], _coconut_sentinel)  #347 (line in Coconut source)
                            _coconut_match_temp_133 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_131[1], _coconut_sentinel)  #347 (line in Coconut source)
                            _coconut_match_temp_134 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_131[2], _coconut_sentinel)  #347 (line in Coconut source)
                            if (_coconut_match_temp_132 is not _coconut_sentinel) and (_coconut_match_temp_133 is not _coconut_sentinel) and (_coconut_match_temp_134 is not _coconut_sentinel):  #347 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_132  #347 (line in Coconut source)
                                _coconut_match_set_name_alt_start = _coconut_match_temp_133  #347 (line in Coconut source)
                                _coconut_match_set_name_alt_user = _coconut_match_temp_134  #347 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #347 (line in Coconut source)
                        if _coconut_case_match_check_2:  #347 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #347 (line in Coconut source)
                                right = _coconut_match_set_name_right  #347 (line in Coconut source)
                            if _coconut_match_set_name_alt_start is not _coconut_sentinel:  #347 (line in Coconut source)
                                alt_start = _coconut_match_set_name_alt_start  #347 (line in Coconut source)
                            if _coconut_match_set_name_alt_user is not _coconut_sentinel:  #347 (line in Coconut source)
                                alt_user = _coconut_match_set_name_alt_user  #347 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #347 (line in Coconut source)
            return _coconut_tail_call(_parse, right, ctx, alt_start, alt_user, (_OrElseK(alt_start, error.err), above))  #348 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #349 (line in Coconut source)
        if TYPE_CHECKING:  #349 (line in Coconut source)
            else_err = _coconut_sentinel  #349 (line in Coconut source)
        _coconut_match_temp_135 = _OrElseK  #349 (line in Coconut source)
        _coconut_match_temp_136 = _coconut.getattr(_coconut_match_temp_135, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_135, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_135)  #349 (line in Coconut source)
        _coconut_case_match_check_2 = True  #349 (line in Coconut source)
        if _coconut_case_match_check_2:  #349 (line in Coconut source)
            _coconut_case_match_check_2 = False  #349 (line in Coconut source)
            if not _coconut_case_match_check_2:  #349 (line in Coconut source)
                _coconut_match_set_name_else_err = _coconut_sentinel  #349 (line in Coconut source)
                if (_coconut_match_temp_136) and (_coconut.isinstance(_coconut_case_match_to_2, _OrElseK)):  #349 (line in Coconut source)
                    if TYPE_CHECKING:  #349 (line in Coconut source)
                        _coconut_match_temp_137 = _coconut_case_match_to_2  #349 (line in Coconut source)
                    else:  #349 (line in Coconut source)
                        _coconut_match_temp_137 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #349 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_137) >= 2:  #349 (line in Coconut source)
                        _coconut_match_set_name_else_err = _coconut_match_temp_137[1]  #349 (line in Coconut source)
                        _coconut_match_temp_138 = (_coconut.len(_coconut_match_temp_137) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_137) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_137[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_137) == 2  #349 (line in Coconut source)
                        if _coconut_match_temp_138:  #349 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #349 (line in Coconut source)
                if _coconut_case_match_check_2:  #349 (line in Coconut source)
                    if _coconut_match_set_name_else_err is not _coconut_sentinel:  #349 (line in Coconut source)
                        else_err = _coconut_match_set_name_else_err  #349 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #349 (line in Coconut source)
                if (not _coconut_match_temp_136) and (_coconut.isinstance(_coconut_case_match_to_2, _OrElseK)):  #349 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_self_match(_OrElseK, _coconut_case_match_to_2)  # type: _coconut.bool  #349 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #349 (line in Coconut source)
                if _coconut_case_match_check_2:  #349 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #349 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #349 (line in Coconut source)
                        if _coconut_match_temp_139:  #349 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_OrElseK' only supports 1)")  #349 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #349 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #349 (line in Coconut source)
                        _coconut_match_set_name_else_err = _coconut_sentinel  #349 (line in Coconut source)
                        if not _coconut_match_temp_139:  #349 (line in Coconut source)
                            _coconut_match_temp_140 = _coconut.getattr(_OrElseK, '__match_args__', ())  # type: _coconut.typing.Any  #349 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_140, _coconut.tuple):  #349 (line in Coconut source)
                                raise _coconut.TypeError("_OrElseK.__match_args__ must be a tuple")  #349 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_140) < 2:  #349 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_OrElseK' only supports %s)" % (_coconut.len(_coconut_match_temp_140),))  #349 (line in Coconut source)
                            _coconut_match_temp_141 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_140[0], _coconut_sentinel)  #349 (line in Coconut source)
                            _coconut_match_temp_142 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_140[1], _coconut_sentinel)  #349 (line in Coconut source)
                            if (_coconut_match_temp_141 is not _coconut_sentinel) and (_coconut_match_temp_142 is not _coconut_sentinel):  #349 (line in Coconut source)
                                _coconut_match_set_name_else_err = _coconut_match_temp_142  #349 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #349 (line in Coconut source)
                        if _coconut_case_match_check_2:  #349 (line in Coconut source)
                            if _coconut_match_set_name_else_err is not _coconut_sentinel:  #349 (line in Coconut source)
                                else_err = _coconut_match_set_name_else_err  #349 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #349 (line in Coconut source)
            return _coconut_tail_call(_reply, _Error(_merge(else_err, error.err), False), ctx, above)  #350 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #351 (line in Coconut source)
        if TYPE_CHECKING:  #351 (line in Coconut source)
            labels = _coconut_sentinel  #351 (line in Coconut source)
        _coconut_match_temp_143 = _LabelK  #351 (line in Coconut source)
        _coconut_match_temp_144 = _coconut.getattr(_coconut_match_temp_143, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_143, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_143)  #351 (line in Coconut source)
        _coconut_case_match_check_2 = True  #351 (line in Coconut source)
        if _coconut_case_match_check_2:  #351 (line in Coconut source)
            _coconut_case_match_check_2 = False  #351 (line in Coconut source)
            if not _coconut_case_match_check_2:  #351 (line in Coconut source)
                _coconut_match_set_name_labels = _coconut_sentinel  #351 (line in Coconut source)
                if (_coconut_match_temp_144) and (_coconut.isinstance(_coconut_case_match_to_2, _LabelK)):  #351 (line in Coconut source)
                    if TYPE_CHECKING:  #351 (line in Coconut source)
                        _coconut_match_temp_145 = _coconut_case_match_to_2  #351 (line in Coconut source)
                    else:  #351 (line in Coconut source)
                        _coconut_match_temp_145 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #351 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_145) >= 2:  #351 (line in Coconut source)
                        _coconut_match_set_name_labels = _coconut_match_temp_145[0]  #351 (line in Coconut source)
                        _coconut_match_temp_146 = (_coconut.len(_coconut_match_temp_145) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_145) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_145[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_145) == 2  #351 (line in Coconut source)
                        if _coconut_match_temp_146:  #351 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #351 (line in Coconut source)
                if _coconut_case_match_check_2:  #351 (line in Coconut source)
                    if _coconut_match_set_name_labels is not _coconut_sentinel:  #351 (line in Coconut source)
                        labels = _coconut_match_set_name_labels  #351 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #351 (line in Coconut source)
                if (not _coconut_match_temp_144) and (_coconut.isinstance(_coconut_case_match_to_2, _LabelK)):  #351 (line in Coconut source)
                    _coconut_match_temp_147 = _coconut_self_match(_LabelK, _coconut_case_match_to_2)  # type: _coconut.bool  #351 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #351 (line in Coconut source)
                if _coconut_case_match_check_2:  #351 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #351 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #351 (line in Coconut source)
                        if _coconut_match_temp_147:  #351 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LabelK' only supports 1)")  #351 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #351 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #351 (line in Coconut source)
                        _coconut_match_set_name_labels = _coconut_sentinel  #351 (line in Coconut source)
                        if not _coconut_match_temp_147:  #351 (line in Coconut source)
                            _coconut_match_temp_148 = _coconut.getattr(_LabelK, '__match_args__', ())  # type: _coconut.typing.Any  #351 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_148, _coconut.tuple):  #351 (line in Coconut source)
                                raise _coconut.TypeError("_LabelK.__match_args__ must be a tuple")  #351 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_148) < 2:  #351 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_LabelK' only supports %s)" % (_coconut.len(_coconut_match_temp_148),))  #351 (line in Coconut source)
                            _coconut_match_temp_149 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_148[0], _coconut_sentinel)  #351 (line in Coconut source)
                            _coconut_match_temp_150 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_148[1], _coconut_sentinel)  #351 (line in Coconut source)
                            if (_coconut_match_temp_149 is not _coconut_sentinel) and (_coconut_match_temp_150 is not _coconut_sentinel):  #351 (line in Coconut source)
                                _coconut_match_set_name_labels = _coconut_match_temp_149  #351 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #351 (line in Coconut source)
                        if _coconut_case_match_check_2:  #351 (line in Coconut source)
                            if _coconut_match_set_name_labels is not _coconut_sentinel:  #351 (line in Coconut source)
                                labels = _coconut_match_set_name_labels  #351 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #351 (line in Coconut source)
            return _coconut_tail_call(_reply, _Error(_set_expect(error.err, labels), False), ctx, above)  #352 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #353 (line in Coconut source)
        if TYPE_CHECKING:  #353 (line in Coconut source)
            items = _coconut_sentinel  #353 (line in Coconut source)
            done_start = _coconut_sentinel  #353 (line in Coconut source)
            done_user = _coconut_sentinel  #353 (line in Coconut source)
        _coconut_match_temp_151 = _ManyK  #353 (line in Coconut source)
        _coconut_match_temp_152 = _coconut.getattr(_coconut_match_temp_151, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_151, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_151)  #353 (line in Coconut source)
        _coconut_case_match_check_2 = True  #353 (line in Coconut source)
        if _coconut_case_match_check_2:  #353 (line in Coconut source)
            _coconut_case_match_check_2 = False  #353 (line in Coconut source)
            if not _coconut_case_match_check_2:  #353 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #353 (line in Coconut source)
                _coconut_match_set_name_done_start = _coconut_sentinel  #353 (line in Coconut source)
                _coconut_match_set_name_done_user = _coconut_sentinel  #353 (line in Coconut source)
                if (_coconut_match_temp_152) and (_coconut.isinstance(_coconut_case_match_to_2, _ManyK)):  #353 (line in Coconut source)
                    if TYPE_CHECKING:  #353 (line in Coconut source)
                        _coconut_match_temp_153 = _coconut_case_match_to_2  #353 (line in Coconut source)
                    else:  #353 (line in Coconut source)
                        _coconut_match_temp_153 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #353 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_153) >= 4:  #353 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_153[1]  #353 (line in Coconut source)
                        _coconut_match_set_name_done_start = _coconut_match_temp_153[2]  #353 (line in Coconut source)
                        _coconut_match_set_name_done_user = _coconut_match_temp_153[3]  #353 (line in Coconut source)
                        _coconut_match_temp_154 = (_coconut.len(_coconut_match_temp_153) <= 4 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 4 else _coconut.len(_coconut_match_temp_153) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_153[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(4, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_153) == 4  #353 (line in Coconut source)
                        if _coconut_match_temp_154:  #353 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #353 (line in Coconut source)
                if _coconut_case_match_check_2:  #353 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #353 (line in Coconut source)
                        items = _coconut_match_set_name_items  #353 (line in Coconut source)
                    if _coconut_match_set_name_done_start is not _coconut_sentinel:  #353 (line in Coconut source)
                        done_start = _coconut_match_set_name_done_start  #353 (line in Coconut source)
                    if _coconut_match_set_name_done_user is not _coconut_sentinel:  #353 (line in Coconut source)
                        done_user = _coconut_match_set_name_done_user  #353 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #353 (line in Coconut source)
                if (not _coconut_match_temp_152) and (_coconut.isinstance(_coconut_case_match_to_2, _ManyK)):  #353 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_self_match(_ManyK, _coconut_case_match_to_2)  # type: _coconut.bool  #353 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #353 (line in Coconut source)
                if _coconut_case_match_check_2:  #353 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #353 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #353 (line in Coconut source)
                        if _coconut_match_temp_155:  #353 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_ManyK' only supports 1)")  #353 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #353 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #353 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #353 (line in Coconut source)
                        _coconut_match_set_name_done_start = _coconut_sentinel  #353 (line in Coconut source)
                        _coconut_match_set_name_done_user = _coconut_sentinel  #353 (line in Coconut source)
                        if not _coconut_match_temp_155:  #353 (line in Coconut source)
                            _coconut_match_temp_156 = _coconut.getattr(_ManyK, '__match_args__', ())  # type: _coconut.typing.Any  #353 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_156, _coconut.tuple):  #353 (line in Coconut source)
                                raise _coconut.TypeError("_ManyK.__match_args__ must be a tuple")  #353 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_156) < 4:  #353 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_ManyK' only supports %s)" % (_coconut.len(_coconut_match_temp_156),))  #353 (line in Coconut source)
                            _coconut_match_temp_157 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_156[0], _coconut_sentinel)  #353 (line in Coconut source)
                            _coconut_match_temp_158 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_156[1], _coconut_sentinel)  #353 (line in Coconut source)
                            _coconut_match_temp_159 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_156[2], _coconut_sentinel)  #353 (line in Coconut source)
                            _coconut_match_temp_160 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_156[3], _coconut_sentinel)  #353 (line in Coconut source)
                            if (_coconut_match_temp_157 is not _coconut_sentinel) and (_coconut_match_temp_158 is not _coconut_sentinel) and (_coconut_match_temp_159 is not _coconut_sentinel) and (_coconut_match_temp_160 is not _coconut_sentinel):  #353 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_158  #353 (line in Coconut source)
                                _coconut_match_set_name_done_start = _coconut_match_temp_159  #353 (line in Coconut source)
                                _coconut_match_set_name_done_user = _coconut_match_temp_160  #353 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #353 (line in Coconut source)
                        if _coconut_case_match_check_2:  #353 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #353 (line in Coconut source)
                                items = _coconut_match_set_name_items  #353 (line in Coconut source)
                            if _coconut_match_set_name_done_start is not _coconut_sentinel:  #353 (line in Coconut source)
                                done_start = _coconut_match_set_name_done_start  #353 (line in Coconut source)
                            if _coconut_match_set_name_done_user is not _coconut_sentinel:  #353 (line in Coconut source)
                                done_user = _coconut_match_set_name_done_user  #353 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #353 (line in Coconut source)
            return _coconut_tail_call(_reply, _Ok(_unroll(items), done_start, done_user, error.err), ctx, above)  #354 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #355 (line in Coconut source)
        pass  #356 (line in Coconut source)
    return _coconut_tail_call(_reply, error, ctx, above)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_error)  #340 (line in Coconut source)


def _unroll(items: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #360 (line in Coconut source)
    """The list a cons list (x, (y, (z, ()))) built in reverse holds, in order."""  #361 (line in Coconut source)
    return ((list)((reversed)((list)((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, iterate(_coconut.operator.itemgetter((1)), items)))))))  #362 (line in Coconut source)


# Running parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #360 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def runParser(p: T.Any, state: T.Any, name: str, inp: str) -> Either:  #375 (line in Coconut source)
    """
    runParser :: Parsec s u a -> u -> SourceName -> s -> Either ParseError a
    """  #378 (line in Coconut source)
    _coconut_case_match_to_3 = _parse(asParsec(p), _Ctx(inp, name), 0, state, ())  #379 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #380 (line in Coconut source)
    if TYPE_CHECKING:  #380 (line in Coconut source)
        x = _coconut_sentinel  #380 (line in Coconut source)
    _coconut_match_temp_161 = _Ok  #380 (line in Coconut source)
    _coconut_match_temp_162 = _coconut.getattr(_coconut_match_temp_161, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_161, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_161)  #380 (line in Coconut source)
    _coconut_case_match_check_3 = True  #380 (line in Coconut source)
    if _coconut_case_match_check_3:  #380 (line in Coconut source)
        _coconut_case_match_check_3 = False  #380 (line in Coconut source)
        if not _coconut_case_match_check_3:  #380 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #380 (line in Coconut source)
            if (_coconut_match_temp_162) and (_coconut.isinstance(_coconut_case_match_to_3, _Ok)):  #380 (line in Coconut source)
                if TYPE_CHECKING:  #380 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_case_match_to_3  #380 (line in Coconut source)
                else:  #380 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #380 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_163) >= 4:  #380 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_163[0]  #380 (line in Coconut source)
                    _coconut_match_temp_164 = (_coconut.len(_coconut_match_temp_163) <= 4 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 4 else _coconut.len(_coconut_match_temp_163) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_163[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(4, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_163) == 4  #380 (line in Coconut source)
                    if _coconut_match_temp_164:  #380 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #380 (line in Coconut source)
            if _coconut_case_match_check_3:  #380 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #380 (line in Coconut source)
                    x = _coconut_match_set_name_x  #380 (line in Coconut source)

        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #380 (line in Coconut source)
            if (not _coconut_match_temp_162) and (_coconut.isinstance(_coconut_case_match_to_3, _Ok)):  #380 (line in Coconut source)
                _coconut_match_temp_165 = _coconut_self_match(_Ok, _coconut_case_match_to_3)  # type: _coconut.bool  #380 (line in Coconut source)
                _coconut_case_match_check_3 = True  #380 (line in Coconut source)
            if _coconut_case_match_check_3:  #380 (line in Coconut source)
                _coconut_case_match_check_3 = False  #380 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #380 (line in Coconut source)
                    if _coconut_match_temp_165:  #380 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_Ok' only supports 1)")  #380 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #380 (line in Coconut source)

                if not _coconut_case_match_check_3:  #380 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #380 (line in Coconut source)
                    if not _coconut_match_temp_165:  #380 (line in Coconut source)
                        _coconut_match_temp_166 = _coconut.getattr(_Ok, '__match_args__', ())  # type: _coconut.typing.Any  #380 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_166, _coconut.tuple):  #380 (line in Coconut source)
                            raise _coconut.TypeError("_Ok.__match_args__ must be a tuple")  #380 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_166) < 4:  #380 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 4; '_Ok' only supports %s)" % (_coconut.len(_coconut_match_temp_166),))  #380 (line in Coconut source)
                        _coconut_match_temp_167 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_166[0], _coconut_sentinel)  #380 (line in Coconut source)
                        _coconut_match_temp_168 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_166[1], _coconut_sentinel)  #380 (line in Coconut source)
                        _coconut_match_temp_169 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_166[2], _coconut_sentinel)  #380 (line in Coconut source)
                        _coconut_match_temp_170 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_166[3], _coconut_sentinel)  #380 (line in Coconut source)
                        if (_coconut_match_temp_167 is not _coconut_sentinel) and (_coconut_match_temp_168 is not _coconut_sentinel) and (_coconut_match_temp_169 is not _coconut_sentinel) and (_coconut_match_temp_170 is not _coconut_sentinel):  #380 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_167  #380 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #380 (line in Coconut source)
                    if _coconut_case_match_check_3:  #380 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #380 (line in Coconut source)
                            x = _coconut_match_set_name_x  #380 (line in Coconut source)




    if _coconut_case_match_check_3 is True:  #380 (line in Coconut source)
        return _coconut_tail_call(Right, x)  #381 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #382 (line in Coconut source)
        if TYPE_CHECKING:  #382 (line in Coconut source)
            err = _coconut_sentinel  #382 (line in Coconut source)
        _coconut_match_temp_171 = _Error  #382 (line in Coconut source)
        _coconut_match_temp_172 = _coconut.getattr(_coconut_match_temp_171, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_171, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_171)  #382 (line in Coconut source)
        _coconut_case_match_check_3 = True  #382 (line in Coconut source)
        if _coconut_case_match_check_3:  #382 (line in Coconut source)
            _coconut_case_match_check_3 = False  #382 (line in Coconut source)
            if not _coconut_case_match_check_3:  #382 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #382 (line in Coconut source)
                if (_coconut_match_temp_172) and (_coconut.isinstance(_coconut_case_match_to_3, _Error)):  #382 (line in Coconut source)
                    if TYPE_CHECKING:  #382 (line in Coconut source)
                        _coconut_match_temp_173 = _coconut_case_match_to_3  #382 (line in Coconut source)
                    else:  #382 (line in Coconut source)
                        _coconut_match_temp_173 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #382 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_173) >= 2:  #382 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_173[0]  #382 (line in Coconut source)
                        _coconut_match_temp_174 = (_coconut.len(_coconut_match_temp_173) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_173) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_173[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_173) == 2  #382 (line in Coconut source)
                        if _coconut_match_temp_174:  #382 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #382 (line in Coconut source)
                if _coconut_case_match_check_3:  #382 (line in Coconut source)
                    if _coconut_match_set_name_err is not _coconut_sentinel:  #382 (line in Coconut source)
                        err = _coconut_match_set_name_err  #382 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #382 (line in Coconut source)
                if (not _coconut_match_temp_172) and (_coconut.isinstance(_coconut_case_match_to_3, _Error)):  #382 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_self_match(_Error, _coconut_case_match_to_3)  # type: _coconut.bool  #382 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #382 (line in Coconut source)
                if _coconut_case_match_check_3:  #382 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #382 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #382 (line in Coconut source)
                        if _coconut_match_temp_175:  #382 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Error' only supports 1)")  #382 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #382 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #382 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_sentinel  #382 (line in Coconut source)
                        if not _coconut_match_temp_175:  #382 (line in Coconut source)
                            _coconut_match_temp_176 = _coconut.getattr(_Error, '__match_args__', ())  # type: _coconut.typing.Any  #382 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_176, _coconut.tuple):  #382 (line in Coconut source)
                                raise _coconut.TypeError("_Error.__match_args__ must be a tuple")  #382 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_176) < 2:  #382 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Error' only supports %s)" % (_coconut.len(_coconut_match_temp_176),))  #382 (line in Coconut source)
                            _coconut_match_temp_177 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_176[0], _coconut_sentinel)  #382 (line in Coconut source)
                            _coconut_match_temp_178 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_176[1], _coconut_sentinel)  #382 (line in Coconut source)
                            if (_coconut_match_temp_177 is not _coconut_sentinel) and (_coconut_match_temp_178 is not _coconut_sentinel):  #382 (line in Coconut source)
                                _coconut_match_set_name_err = _coconut_match_temp_177  #382 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #382 (line in Coconut source)
                        if _coconut_case_match_check_3:  #382 (line in Coconut source)
                            if _coconut_match_set_name_err is not _coconut_sentinel:  #382 (line in Coconut source)
                                err = _coconut_match_set_name_err  #382 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #382 (line in Coconut source)
            return _coconut_tail_call(Left, ParseError(_position(name, inp, err.index), err.messages))  #383 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #379 (line in Coconut source)
        if TYPE_CHECKING:  #379 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Ok):  #379 (line in Coconut source)
                _coconut.match_already_handled()  #379 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_3, _Error):  #379 (line in Coconut source)
                _coconut.match_already_handled()  #379 (line in Coconut source)
            else:  #379 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #379 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #379 (line in Coconut source)

    raise TypeError("not a reply")  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #375 (line in Coconut source)


runP = runParser  #387 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def parse(p: T.Any, name: str, inp: str) -> Either:  #390 (line in Coconut source)
    """
    parse :: Parsec s () a -> SourceName -> s -> Either ParseError a
    """  #393 (line in Coconut source)
    return _coconut_tail_call(runParser, p, (), name, inp)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #390 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def parseTest(p: T.Any, inp: str) -> IO:  #397 (line in Coconut source)
    """
    parseTest :: Show a => Parsec s () a -> s -> IO ()
    -- prints the result, or the error
    """  #401 (line in Coconut source)
    _coconut_case_match_to_4 = parse(p, "", inp)  #402 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #403 (line in Coconut source)
    if TYPE_CHECKING:  #403 (line in Coconut source)
        x = _coconut_sentinel  #403 (line in Coconut source)
    _coconut_match_temp_179 = Right  #403 (line in Coconut source)
    _coconut_match_temp_180 = _coconut.getattr(_coconut_match_temp_179, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_179, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_179)  #403 (line in Coconut source)
    _coconut_case_match_check_4 = True  #403 (line in Coconut source)
    if _coconut_case_match_check_4:  #403 (line in Coconut source)
        _coconut_case_match_check_4 = False  #403 (line in Coconut source)
        if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #403 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #403 (line in Coconut source)
            if (_coconut_match_temp_180) and (_coconut.isinstance(_coconut_case_match_to_4, Right)):  #403 (line in Coconut source)
                if TYPE_CHECKING:  #403 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_case_match_to_4  #403 (line in Coconut source)
                else:  #403 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #403 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_181) >= 1:  #403 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_181[0]  #403 (line in Coconut source)
                    _coconut_match_temp_182 = (_coconut.len(_coconut_match_temp_181) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_181) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_181[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_181) == 1  #403 (line in Coconut source)
                    if _coconut_match_temp_182:  #403 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #403 (line in Coconut source)
            if _coconut_case_match_check_4:  #403 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #403 (line in Coconut source)
                    x = _coconut_match_set_name_x  #403 (line in Coconut source)

        if not _coconut_case_match_check_4:  #403 (line in Coconut source)
            if (not _coconut_match_temp_180) and (_coconut.isinstance(_coconut_case_match_to_4, Right)):  #403 (line in Coconut source)
                _coconut_match_temp_183 = _coconut_self_match(Right, _coconut_case_match_to_4)  # type: _coconut.bool  #403 (line in Coconut source)
                _coconut_case_match_check_4 = True  #403 (line in Coconut source)
            if _coconut_case_match_check_4:  #403 (line in Coconut source)
                _coconut_case_match_check_4 = False  #403 (line in Coconut source)
                if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #403 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #403 (line in Coconut source)
                    if _coconut_match_temp_183:  #403 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_case_match_to_4  #403 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #403 (line in Coconut source)
                    if _coconut_case_match_check_4:  #403 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #403 (line in Coconut source)
                            x = _coconut_match_set_name_x  #403 (line in Coconut source)

                if not _coconut_case_match_check_4:  #403 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #403 (line in Coconut source)
                    if not _coconut_match_temp_183:  #403 (line in Coconut source)
                        _coconut_match_temp_184 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #403 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_184, _coconut.tuple):  #403 (line in Coconut source)
                            raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #403 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_184) < 1:  #403 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_184),))  #403 (line in Coconut source)
                        _coconut_match_temp_185 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_184[0], _coconut_sentinel)  #403 (line in Coconut source)
                        if _coconut_match_temp_185 is not _coconut_sentinel:  #403 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_185  #403 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #403 (line in Coconut source)
                    if _coconut_case_match_check_4:  #403 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #403 (line in Coconut source)
                            x = _coconut_match_set_name_x  #403 (line in Coconut source)




    if _coconut_case_match_check_4 is True:  #403 (line in Coconut source)
        return _coconut_tail_call(putStrLn, show(x))  #404 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #405 (line in Coconut source)
        if TYPE_CHECKING:  #405 (line in Coconut source)
            err = _coconut_sentinel  #405 (line in Coconut source)
        _coconut_match_temp_186 = Left  #405 (line in Coconut source)
        _coconut_match_temp_187 = _coconut.getattr(_coconut_match_temp_186, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_186, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_186)  #405 (line in Coconut source)
        _coconut_case_match_check_4 = True  #405 (line in Coconut source)
        if _coconut_case_match_check_4:  #405 (line in Coconut source)
            _coconut_case_match_check_4 = False  #405 (line in Coconut source)
            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #405 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #405 (line in Coconut source)
                if (_coconut_match_temp_187) and (_coconut.isinstance(_coconut_case_match_to_4, Left)):  #405 (line in Coconut source)
                    if TYPE_CHECKING:  #405 (line in Coconut source)
                        _coconut_match_temp_188 = _coconut_case_match_to_4  #405 (line in Coconut source)
                    else:  #405 (line in Coconut source)
                        _coconut_match_temp_188 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #405 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_188) >= 1:  #405 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_188[0]  #405 (line in Coconut source)
                        _coconut_match_temp_189 = (_coconut.len(_coconut_match_temp_188) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_188) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_188[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_188) == 1  #405 (line in Coconut source)
                        if _coconut_match_temp_189:  #405 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #405 (line in Coconut source)
                if _coconut_case_match_check_4:  #405 (line in Coconut source)
                    if _coconut_match_set_name_err is not _coconut_sentinel:  #405 (line in Coconut source)
                        err = _coconut_match_set_name_err  #405 (line in Coconut source)

            if not _coconut_case_match_check_4:  #405 (line in Coconut source)
                if (not _coconut_match_temp_187) and (_coconut.isinstance(_coconut_case_match_to_4, Left)):  #405 (line in Coconut source)
                    _coconut_match_temp_190 = _coconut_self_match(Left, _coconut_case_match_to_4)  # type: _coconut.bool  #405 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #405 (line in Coconut source)
                if _coconut_case_match_check_4:  #405 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #405 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #405 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_sentinel  #405 (line in Coconut source)
                        if _coconut_match_temp_190:  #405 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_case_match_to_4  #405 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #405 (line in Coconut source)
                        if _coconut_case_match_check_4:  #405 (line in Coconut source)
                            if _coconut_match_set_name_err is not _coconut_sentinel:  #405 (line in Coconut source)
                                err = _coconut_match_set_name_err  #405 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #405 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_sentinel  #405 (line in Coconut source)
                        if not _coconut_match_temp_190:  #405 (line in Coconut source)
                            _coconut_match_temp_191 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #405 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_191, _coconut.tuple):  #405 (line in Coconut source)
                                raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #405 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_191) < 1:  #405 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_191),))  #405 (line in Coconut source)
                            _coconut_match_temp_192 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_191[0], _coconut_sentinel)  #405 (line in Coconut source)
                            if _coconut_match_temp_192 is not _coconut_sentinel:  #405 (line in Coconut source)
                                _coconut_match_set_name_err = _coconut_match_temp_192  #405 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #405 (line in Coconut source)
                        if _coconut_case_match_check_4:  #405 (line in Coconut source)
                            if _coconut_match_set_name_err is not _coconut_sentinel:  #405 (line in Coconut source)
                                err = _coconut_match_set_name_err  #405 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #405 (line in Coconut source)
            return _coconut_tail_call(putStrLn, "parse error at " + str(err))  #406 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Right):  #402 (line in Coconut source)
                _coconut.match_already_handled()  #402 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_4, Left):  #402 (line in Coconut source)
                _coconut.match_already_handled()  #402 (line in Coconut source)
            else:  #402 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #402 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #402 (line in Coconut source)

    raise TypeError("not an Either")  #407 (line in Coconut source)


# Primitive parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #397 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def _show_token(c: str) -> str:  #413 (line in Coconut source)
# how Parsec shows an unexpected character: as a one-Char String
    return _coconut_tail_call(show, c)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_token)  #413 (line in Coconut source)


def _show_char(c: str) -> str:  #418 (line in Coconut source)
# how Haskell shows a Char
    return "'" + show(c)[1:-1] + "'"  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_char)  #418 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parsec:  #423 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parsec s u Char
    """  #426 (line in Coconut source)
    return _coconut_tail_call(_Prim, _coconut_partial(_satisfy, pred))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #423 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def _satisfy(pred: _coconut.typing.Callable[[str], bool], ctx: _Ctx, idx: int, user: T.Any) -> _Reply:  #430 (line in Coconut source)
    if idx < len(ctx.inp) and pred(ctx.inp[idx]):  #430 (line in Coconut source)
        return _coconut_tail_call(_Ok, ctx.inp[idx], idx + 1, user, _unknown(idx + 1))  #430 (line in Coconut source)
    return _coconut_tail_call(_Error, _Err(idx, (SysUnExpect(_show_token(ctx.inp[idx]) if idx < len(ctx.inp) else ""),)), False)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfy)  #430 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def string(s: str) -> Parsec:  #437 (line in Coconut source)
    """
    string :: String -> Parsec s u String
    -- consumes input if it matches a nonempty prefix of s, even if it then
    --  fails (wrap it in try_ to backtrack, or use string_)
    """  #442 (line in Coconut source)
    return _coconut_tail_call(_Prim, _coconut_partial(_string, s))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #437 (line in Coconut source)


def _string(s: str, ctx: _Ctx, idx: int, user: T.Any) -> _Reply:  #446 (line in Coconut source)
    _coconut_where_matched_0 = next((i for i, (a, b) in enumerate(zip(s, ctx.inp[idx:])) if a != b), min(len(s), len(ctx.inp) - idx))  #452 (line in Coconut source)
    _coconut_where_found_0 = ctx.inp[idx + _coconut_where_matched_0:idx + _coconut_where_matched_0 + 1]  #455 (line in Coconut source)


    return (_Ok(s, idx + len(s), user, _unknown(idx + len(s))) if ctx.inp.startswith(s, idx) else _Error(_Err(idx, (SysUnExpect(_show_token(_coconut_where_found_0) if _coconut_where_found_0 else ""), Expect(show(s)))), _coconut_where_matched_0 > 0))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #446 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def string_(s: str) -> Parsec:  #458 (line in Coconut source)
    """
    string' :: String -> Parsec s u String
    -- like string, but doesn't consume input when it fails
    """  #462 (line in Coconut source)
    return _coconut_tail_call(try_, string(s))  #463 (line in Coconut source)


#: eof :: Parsec s u ()
#: -- succeeds only at the end of the input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(string_)  #458 (line in Coconut source)


eof: Parsec = _Prim(lambda ctx, idx, user: (_Ok((), idx, user, _unknown(idx)) if idx >= len(ctx.inp) else _Error(_Err(idx, (UnExpect(_show_char(ctx.inp[idx])), Expect("end of input"))), False)))  #468 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #468 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def unexpected(msg: str) -> Parsec:  #475 (line in Coconut source)
    """
    unexpected :: String -> Parsec s u a
    -- fails (without consuming input) with "unexpected msg"
    """  #479 (line in Coconut source)
    return _coconut_tail_call(_Prim, lambda ctx, idx, user: _Error(_Err(idx, (UnExpect(msg),)), False))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #475 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def parserFail(msg: str) -> Parsec:  #483 (line in Coconut source)
    """
    parserFail :: String -> Parsec s u a
    -- fails (without consuming input) with the message msg (also fail)
    """  #487 (line in Coconut source)
    return _coconut_tail_call(_Prim, lambda ctx, idx, user: _Error(_Err(idx, (Msg(msg),)), False))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserFail)  #483 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def try_(p: T.Any) -> Parsec:  #491 (line in Coconut source)
    """
    try :: Parsec s u a -> Parsec s u a
    -- p, but if p fails after consuming input, as if it hadn't consumed any
    """  #495 (line in Coconut source)
    return _coconut_tail_call(_Try, asParsec(p))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #491 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def lookAhead(p: T.Any) -> Parsec:  #499 (line in Coconut source)
    """
    lookAhead :: Parsec s u a -> Parsec s u a
    -- p's result, without consuming input (if p fails after consuming
    --  input, lookAhead does too)
    """  #504 (line in Coconut source)
    return _coconut_tail_call(_LookAhead, asParsec(p))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAhead)  #499 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def label(p: T.Any, msg: str) -> Parsec:  #508 (line in Coconut source)
    """
    label :: Parsec s u a -> String -> Parsec s u a
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    -- if p fails without consuming input, it says it expected msg
    """  #513 (line in Coconut source)
    return _coconut_tail_call(labels, p, (msg,))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #508 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def labels(p: T.Any, msgs: _coconut.typing.Iterable[str]) -> Parsec:  #517 (line in Coconut source)
    """
    labels :: Parsec s u a -> [String] -> Parsec s u a
    """  #520 (line in Coconut source)
    return _coconut_tail_call(_Label, asParsec(p), tuple(msgs))  #521 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(labels)  #517 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def _coconut_op_U3c_U3f_U3e(p, msg) -> Parsec:  #527 (line in Coconut source)
    """
    (<?>) :: Parsec s u a -> String -> Parsec s u a
    """  #530 (line in Coconut source)
    return _coconut_tail_call(label, p, msg)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U3e)  #527 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def many(p: T.Any) -> Parsec:  #534 (line in Coconut source)
    """
    many :: Parsec s u a -> Parsec s u [a]
    -- p zero or more times (p must consume input when it succeeds)
    """  #538 (line in Coconut source)
    return _coconut_tail_call(_Many, asParsec(p))  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #534 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def skipMany(p: T.Any) -> Parsec:  #542 (line in Coconut source)
    """
    skipMany :: Parsec s u a -> Parsec s u ()
    """  #545 (line in Coconut source)
    return _coconut_tail_call(many(p).__fmap__, const(()))  #546 (line in Coconut source)


# State and position:

#: getPosition :: Parsec s u SourcePos
if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #542 (line in Coconut source)


getPosition: Parsec = _Prim(lambda ctx, idx, user: _Ok(_position(ctx.name, ctx.inp, idx), idx, user, _unknown(idx)))  #552 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #552 (line in Coconut source)

#: getInput :: Parsec s u s
#: -- the rest of the input
getInput: Parsec = _Prim(lambda ctx, idx, user: _Ok(ctx.inp[idx:], idx, user, _unknown(idx)))  #556 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #556 (line in Coconut source)

#: getState :: Parsec s u u
getState: Parsec = _Prim(lambda ctx, idx, user: _Ok(user, idx, user, _unknown(idx)))  #559 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #559 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def putState(state: T.Any) -> Parsec:  #562 (line in Coconut source)
    """
    putState :: u -> Parsec s u ()
    """  #565 (line in Coconut source)
    return _coconut_tail_call(_Prim, lambda ctx, idx, user: _Ok((), idx, state, _unknown(idx)))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putState)  #562 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def modifyState(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Parsec:  #569 (line in Coconut source)
    """
    modifyState :: (u -> u) -> Parsec s u ()
    """  #572 (line in Coconut source)
    return _coconut_tail_call(_Prim, lambda ctx, idx, user: _Ok((), idx, func(user), _unknown(idx)))  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyState)  #569 (line in Coconut source)


setState = putState  #576 (line in Coconut source)
updateState = modifyState  #577 (line in Coconut source)


# Helpers for building parsers out of parsers:


@_coconut_tco  #583 (line in Coconut source)
def _then(p: T.Any, q: T.Any) -> Parsec:  #583 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__bind__, const(q))  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #583 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #587 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__alt__, q)  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #587 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Parsec:  #591 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__fmap__, func)  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #591 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def _cons_onto(p: T.Any, rest: T.Any) -> Parsec:  #595 (line in Coconut source)
# x <- p; xs <- rest; return (x : xs)
    return _coconut_tail_call(asParsec(p).__bind__, lambda x: _map(lambda xs: [x,] + xs, rest))  #597 (line in Coconut source)


# Text.Parsec.Char:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_onto)  #595 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def char(c: str) -> Parsec:  #603 (line in Coconut source)
    """
    char :: Char -> Parsec s u Char
    """  #606 (line in Coconut source)
    return _coconut_tail_call((_coconut_op_U3c_U3f_U3e), satisfy(((lambda _: _ == c) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == c))), show(c))  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #603 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def oneOf(cs: str) -> Parsec:  #610 (line in Coconut source)
    """
    oneOf :: [Char] -> Parsec s u Char
    """  #613 (line in Coconut source)
    return _coconut_tail_call(satisfy, ((lambda _: _ in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in cs)))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #610 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def noneOf(cs: str) -> Parsec:  #617 (line in Coconut source)
    """
    noneOf :: [Char] -> Parsec s u Char
    """  #620 (line in Coconut source)
    return _coconut_tail_call(satisfy, ((lambda _: _ not in cs) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ not in cs)))  #621 (line in Coconut source)


#: anyChar :: Parsec s u Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #617 (line in Coconut source)


anyChar: Parsec = satisfy(const(True))  #625 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #625 (line in Coconut source)
anyToken = anyChar  #626 (line in Coconut source)

space: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isSpace), "space")  #628 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #628 (line in Coconut source)
spaces: Parsec = (_coconut_op_U3c_U3f_U3e)(skipMany(space), "white space")  #629 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #629 (line in Coconut source)
newline: Parsec = (_coconut_op_U3c_U3f_U3e)(char("\n"), "lf new-line")  #630 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #630 (line in Coconut source)
crlf: Parsec = (_coconut_op_U3c_U3f_U3e)(((_then)(char("\r"), char("\n"))), "crlf new-line")  #631 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #631 (line in Coconut source)
endOfLine: Parsec = (_coconut_op_U3c_U3f_U3e)(((_alt)(newline, crlf)), "new-line")  #632 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #632 (line in Coconut source)
tab: Parsec = (_coconut_op_U3c_U3f_U3e)(char("\t"), "tab")  #633 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #633 (line in Coconut source)
upper: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isUpper), "uppercase letter")  #634 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #634 (line in Coconut source)
lower: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isLower), "lowercase letter")  #635 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #635 (line in Coconut source)
alphaNum: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlphaNum), "letter or digit")  #636 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #636 (line in Coconut source)
letter: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isAlpha), "letter")  #637 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #637 (line in Coconut source)
digit: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isDigit), "digit")  #638 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #638 (line in Coconut source)
hexDigit: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isHexDigit), "hexadecimal digit")  #639 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #639 (line in Coconut source)
octDigit: Parsec = (_coconut_op_U3c_U3f_U3e)(satisfy(isOctDigit), "octal digit")  #640 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #640 (line in Coconut source)


# Text.Parsec.Combinator:


def choice(ps: _coconut.typing.Iterable[T.Any]) -> Parsec:  #646 (line in Coconut source)
    """
    choice :: [Parsec s u a] -> Parsec s u a
    """  #649 (line in Coconut source)
    return reduce(lambda acc, p: _alt(p, acc), reversed(list(ps)), parserZero)  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #646 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def option(x: T.Any, p: T.Any) -> Parsec:  #653 (line in Coconut source)
    """
    option :: a -> Parsec s u a -> Parsec s u a
    """  #656 (line in Coconut source)
    return _coconut_tail_call(_alt, p, _Pure(x))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #653 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def optionMaybe(p: T.Any) -> Parsec:  #660 (line in Coconut source)
    """
    optionMaybe :: Parsec s u a -> Parsec s u (Maybe a)
    """  #663 (line in Coconut source)
    return _coconut_tail_call(option, nothing, _map(Just, p))  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionMaybe)  #660 (line in Coconut source)


@_coconut_tco  #667 (line in Coconut source)
def optional(p: T.Any) -> Parsec:  #667 (line in Coconut source)
    """
    optional :: Parsec s u a -> Parsec s u ()
    """  #670 (line in Coconut source)
    return _coconut_tail_call(_alt, _then(p, _Pure(())), _Pure(()))  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #667 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def between(open: T.Any, close: T.Any, p: T.Any) -> Parsec:  #674 (line in Coconut source)
    """
    between :: Parsec s u open -> Parsec s u close -> Parsec s u a -> Parsec s u a
    """  #677 (line in Coconut source)
    return _coconut_tail_call(_then, open, asParsec(p).__bind__(lambda x: _then(close, _Pure(x))))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #674 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def skipMany1(p: T.Any) -> Parsec:  #681 (line in Coconut source)
    """
    skipMany1 :: Parsec s u a -> Parsec s u ()
    """  #684 (line in Coconut source)
    return _coconut_tail_call(_then, p, skipMany(p))  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany1)  #681 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def many1(p: T.Any) -> Parsec:  #688 (line in Coconut source)
    """
    many1 :: Parsec s u a -> Parsec s u [a]
    """  #691 (line in Coconut source)
    return _coconut_tail_call(_cons_onto, p, many(p))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #688 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def sepBy1(p: T.Any, sep: T.Any) -> Parsec:  #695 (line in Coconut source)
    """
    sepBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #698 (line in Coconut source)
    return _coconut_tail_call(_cons_onto, p, many(_then(sep, p)))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #695 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def sepBy(p: T.Any, sep: T.Any) -> Parsec:  #702 (line in Coconut source)
    """
    sepBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #705 (line in Coconut source)
    return _coconut_tail_call(_alt, sepBy1(p, sep), _Pure([]))  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #702 (line in Coconut source)


@_coconut_tco  #709 (line in Coconut source)
def endBy1(p: T.Any, sep: T.Any) -> Parsec:  #709 (line in Coconut source)
    """
    endBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #712 (line in Coconut source)
    return _coconut_tail_call(many1, asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #709 (line in Coconut source)


@_coconut_tco  #716 (line in Coconut source)
def endBy(p: T.Any, sep: T.Any) -> Parsec:  #716 (line in Coconut source)
    """
    endBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #719 (line in Coconut source)
    return _coconut_tail_call(many, asParsec(p).__bind__(lambda x: _then(sep, _Pure(x))))  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #716 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def sepEndBy1(p: T.Any, sep: T.Any) -> Parsec:  #723 (line in Coconut source)
    """
    sepEndBy1 :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    -- separated by sep, optionally ending with it
    """  #727 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__bind__, lambda x: _alt(_then(sep, _map(lambda xs: [x,] + xs, lazy(lambda: sepEndBy(p, sep)))), _Pure([x,])))  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #723 (line in Coconut source)


@_coconut_tco  #731 (line in Coconut source)
def sepEndBy(p: T.Any, sep: T.Any) -> Parsec:  #731 (line in Coconut source)
    """
    sepEndBy :: Parsec s u a -> Parsec s u sep -> Parsec s u [a]
    """  #734 (line in Coconut source)
    return _coconut_tail_call(_alt, sepEndBy1(p, sep), _Pure([]))  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #731 (line in Coconut source)


@_coconut_tco  #738 (line in Coconut source)
def count(n: int, p: T.Any) -> Parsec:  #738 (line in Coconut source)
    """
    count :: Int -> Parsec s u a -> Parsec s u [a]
    -- p exactly n times
    """  #742 (line in Coconut source)
    if n > 0:  #743 (line in Coconut source)
        return reduce(lambda acc, _: _cons_onto(p, acc), range(n), _Pure([]))  #743 (line in Coconut source)
    return _coconut_tail_call(_Pure, [])  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #738 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def chainl1(p: T.Any, op: T.Any) -> Parsec:  #746 (line in Coconut source)
    """
    chainl1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined left-associatively
    """  #750 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__bind__, _coconut_partial(_chainl_rest, p, op))  #751 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl1)  #746 (line in Coconut source)


@_coconut_tco  #754 (line in Coconut source)
def _chainl_rest(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #754 (line in Coconut source)
    return _coconut_tail_call(_alt, asParsec(op).__bind__(lambda f: asParsec(p).__bind__(lambda y: _chainl_rest(p, op, f(x, y)))), _Pure(x))  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chainl_rest)  #754 (line in Coconut source)


@_coconut_tco  #758 (line in Coconut source)
def chainl(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #758 (line in Coconut source)
    """
    chainl :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #761 (line in Coconut source)
    return _coconut_tail_call(option, x, chainl1(p, op))  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainl)  #758 (line in Coconut source)


@_coconut_tco  #765 (line in Coconut source)
def chainr1(p: T.Any, op: T.Any) -> Parsec:  #765 (line in Coconut source)
    """
    chainr1 :: Parsec s u a -> Parsec s u (a -> a -> a) -> Parsec s u a
    -- one or more p separated by op, combined right-associatively
    """  #769 (line in Coconut source)
    return _coconut_tail_call(asParsec(p).__bind__, lambda x: _alt(asParsec(op).__bind__(lambda f: _map(lambda y: f(x, y), lazy(lambda: chainr1(p, op)))), _Pure(x)))  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr1)  #765 (line in Coconut source)


@_coconut_tco  #775 (line in Coconut source)
def chainr(p: T.Any, op: T.Any, x: T.Any) -> Parsec:  #775 (line in Coconut source)
    """
    chainr :: Parsec s u a -> Parsec s u (a -> a -> a) -> a -> Parsec s u a
    """  #778 (line in Coconut source)
    return _coconut_tail_call(option, x, chainr1(p, op))  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chainr)  #775 (line in Coconut source)


@_coconut_tco  #782 (line in Coconut source)
def manyTill(p: T.Any, end: T.Any) -> Parsec:  #782 (line in Coconut source)
    """
    manyTill :: Parsec s u a -> Parsec s u end -> Parsec s u [a]
    -- p until end succeeds (end's result is dropped)
    """  #786 (line in Coconut source)
    return _coconut_tail_call(_alt, _then(end, _Pure([])), _cons_onto(p, lazy(lambda: manyTill(p, end))))  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #782 (line in Coconut source)


@_coconut_tco  #790 (line in Coconut source)
def notFollowedBy(p: T.Any) -> Parsec:  #790 (line in Coconut source)
    """
    notFollowedBy :: Show a => Parsec s u a -> Parsec s u ()
    -- succeeds (without consuming input) only if p fails
    """  #794 (line in Coconut source)
    return _coconut_tail_call(try_, _alt(try_(p).__bind__(lambda x: unexpected(_show_char(x) if (isinstance)(x, str) and len(x) == 1 else show(x))), _Pure(())))  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notFollowedBy)  #790 (line in Coconut source)


__all__ = ["SourcePos", "sourceName", "sourceLine", "sourceColumn", "Message", "SysUnExpect", "UnExpect", "Expect", "Msg", "messageString", "ParseError", "errorPos", "errorMessages", "errorIsUnknown", "showErrorMessages", "Parsec", "Parser", "GenParser", "parserZero", "asParsec", "lazy", "runParser", "runP", "parse", "parseTest", "satisfy", "string", "string_", "eof", "unexpected", "parserFail", "try_", "lookAhead", "label", "labels", "_coconut_op_U3c_U3f_U3e", "many", "skipMany", "getPosition", "getInput", "getState", "putState", "modifyState", "setState", "updateState", "char", "oneOf", "noneOf", "anyChar", "anyToken", "space", "spaces", "newline", "crlf", "endOfLine", "tab", "upper", "lower", "alphaNum", "letter", "digit", "hexDigit", "octDigit", "choice", "option", "optionMaybe", "optional", "between", "skipMany1", "many1", "sepBy", "sepBy1", "endBy", "endBy1", "sepEndBy", "sepEndBy1", "count", "chainl", "chainl1", "chainr", "chainr1", "manyTill", "notFollowedBy"]  #803 (line in Coconut source)
