#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7ba49eac

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/PipeTable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.PipeTable: GitHub's tables, whose cells have "|"s
between them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.foldable import mapM  #10 (line in Coconut source)
from prelude.base.instances import instance  #11 (line in Coconut source)
from prelude.base.instances import noInstance  #11 (line in Coconut source)
from prelude.base.instances import overloaded  #11 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockNode  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockParser  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockSpec  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartMatch  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartResult  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import addNodeToStack  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import bspec  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import getBlockOutput  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import runInlineParser  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import _modify  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import _new_node  #13 (line in Coconut source)
from prelude.Commonmark.Blocks import _with_data  #13 (line in Coconut source)
from prelude.Commonmark.Html import Html  #27 (line in Coconut source)
from prelude.Commonmark.Html import addAttribute  #27 (line in Coconut source)
from prelude.Commonmark.Html import htmlBlock  #27 (line in Coconut source)
from prelude.Commonmark.Html import htmlInline  #27 (line in Coconut source)
from prelude.Commonmark.Html import htmlRaw  #27 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #28 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #29 (line in Coconut source)
from prelude.Commonmark.Tokens import SourcePos  #29 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #29 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #29 (line in Coconut source)
from prelude.Commonmark.Tokens import TokType  #29 (line in Coconut source)
from prelude.Commonmark.TokParsers import atLineEnd  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import blankLine  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import nonindentSpaces  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyTok  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipSpaces  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #30 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #31 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #31 (line in Coconut source)
from prelude.Text.Parsec import getState  #31 (line in Coconut source)
from prelude.Text.Parsec import lazy  #31 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #31 (line in Coconut source)
from prelude.Text.Parsec import many  #31 (line in Coconut source)
from prelude.Text.Parsec import many1  #31 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #31 (line in Coconut source)
from prelude.Text.Parsec import option  #31 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #31 (line in Coconut source)
from prelude.Text.Parsec import runParser  #31 (line in Coconut source)
from prelude.Text.Parsec import try_  #31 (line in Coconut source)


class _coconut_union_ColAlignment(_coconut.union_base):  #47 (line in Coconut source)
    """
    data ColAlignment = LeftAlignedCol | CenterAlignedCol | RightAlignedCol | DefaultAlignedCol
    """  #50 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LeftAlignedCol], _coconut.typing.Type[CenterAlignedCol], _coconut.typing.Type[RightAlignedCol], _coconut.typing.Type[DefaultAlignedCol]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColAlignment]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('LeftAlignedCol', 'CenterAlignedCol', 'RightAlignedCol', 'DefaultAlignedCol')  #47 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ColAlignment'))(_coconut_union_ColAlignment)  #47 (line in Coconut source)
class LeftAlignedCol(_coconut_union_ColAlignment, _coconut.collections.namedtuple("LeftAlignedCol", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class CenterAlignedCol(_coconut_union_ColAlignment, _coconut.collections.namedtuple("CenterAlignedCol", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class RightAlignedCol(_coconut_union_ColAlignment, _coconut.collections.namedtuple("RightAlignedCol", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class DefaultAlignedCol(_coconut_union_ColAlignment, _coconut.collections.namedtuple("DefaultAlignedCol", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)



if TYPE_CHECKING:  #47 (line in Coconut source)
    ColAlignment = LeftAlignedCol | CenterAlignedCol | RightAlignedCol | DefaultAlignedCol  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_ColAlignment.__union_variants__ = (LeftAlignedCol, CenterAlignedCol, RightAlignedCol, DefaultAlignedCol)  #47 (line in Coconut source)
    _coconut_union_ColAlignment.__union__ = _coconut_union_ColAlignment  #47 (line in Coconut source)
    ColAlignment = _coconut_union_ColAlignment  #47 (line in Coconut source)

class PipeTableData(_coconut.typing.NamedTuple("PipeTableData", [("pipeTableAlignments", 'T.List[ColAlignment]'), ("pipeTableHeaders", 'T.List[T.List[Tok]]'), ("pipeTableRows", 'T.Tuple[T.List[T.List[Tok]], ...]'), ("pipeTableMissing", 'int')])):  #57 (line in Coconut source)
    """
    data PipeTableData = PipeTableData
      { pipeTableAlignments :: [ColAlignment]
      , pipeTableHeaders :: [[Tok]]
      , pipeTableRows :: [[[Tok]]]   -- with the last first
      , pipeTableMissing :: Int      -- how many cells the rows don't have
      }
    """  #70 (line in Coconut source)


    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('pipeTableAlignments', 'pipeTableHeaders', 'pipeTableRows', 'pipeTableMissing')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        pipeTableAlignments: T.List[ColAlignment]  #57 (line in Coconut source)
        pipeTableHeaders: T.List[T.List[Tok]]  #57 (line in Coconut source)
        pipeTableRows: T.Tuple[T.List[T.List[Tok]], ...]  #57 (line in Coconut source)
        pipeTableMissing: int  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pipeTableAlignments, pipeTableHeaders, pipeTableRows, pipeTableMissing,) = _coconut.data_field_getters(4)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    def __new__(cls,  #57 (line in Coconut source)
        pipeTableAlignments: T.List[ColAlignment],  #58 (line in Coconut source)
        pipeTableHeaders: T.List[T.List[Tok]],  #59 (line in Coconut source)
        pipeTableRows: T.Tuple[T.List[T.List[Tok]], ...]=(),  #60 (line in Coconut source)
        pipeTableMissing: int=0):  #61 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pipeTableAlignments, pipeTableHeaders, pipeTableRows, pipeTableMissing))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #57 (line in Coconut source)
        _field_defaults = {"pipeTableRows": __new__.__defaults__[0], "pipeTableMissing": __new__.__defaults__[1]}  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pipeTableAlignments', 'pipeTableHeaders', 'pipeTableRows', 'pipeTableMissing'))  #57 (line in Coconut source)

@overloaded  #73 (line in Coconut source)
@_coconut_tco  #74 (line in Coconut source)
def pipeTable(  #74 (line in Coconut source)
    tp: T.Any, alignments: T.List[ColAlignment], headers: T.List[T.Any], rows: T.List[T.List[T.Any]]  #75 (line in Coconut source)
    ) -> T.Any:  #76 (line in Coconut source)
    """
    pipeTable :: HasPipeTable il bl => [ColAlignment] -> [il] -> [[il]] -> bl
    -- first, it's given the type of the result, which implements this with a
    --  static method __pipeTable__
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasPipeTable", tp)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pipeTable)  #73 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _aligned(alignment: ColAlignment, cell: Html) -> Html:  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(alignment: ColAlignment, cell: Html) -> None:  #85 (line in Coconut source)
        if _coconut.isinstance(alignment, LeftAlignedCol) or _coconut.isinstance(alignment, CenterAlignedCol) or _coconut.isinstance(alignment, RightAlignedCol) or _coconut.isinstance(alignment, DefaultAlignedCol):  #85 (line in Coconut source)
            pass  #85 (line in Coconut source)
        else:  #85 (line in Coconut source)
            _coconut.match_must_be_total(alignment)  #85 (line in Coconut source)

else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('1 alignment, cell', {"alignment": 'ColAlignment', "cell": 'Html', "return": 'Html'})  #86 (line in Coconut source)
    def _aligned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        if TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #85 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_set_name_cell = _coconut_sentinel  #87 (line in Coconut source)
                cell = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, LeftAlignedCol):  #87 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is LeftAlignedCol and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, LeftAlignedCol, 'LeftAlignedCol', 0)  #87 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_1  #87 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #87 (line in Coconut source)

                return _coconut_tail_call_of(addAttribute)(("style", "text-align: left;"), cell)  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                _coconut_match_set_name_cell = _coconut_sentinel  #88 (line in Coconut source)
                cell = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, CenterAlignedCol):  #88 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is CenterAlignedCol and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, CenterAlignedCol, 'CenterAlignedCol', 0)  #88 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_4  #88 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #88 (line in Coconut source)

                return _coconut_tail_call_of(addAttribute)(("style", "text-align: center;"), cell)  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                _coconut_match_set_name_cell = _coconut_sentinel  #89 (line in Coconut source)
                cell = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, RightAlignedCol):  #89 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is RightAlignedCol and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, RightAlignedCol, 'RightAlignedCol', 0)  #89 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_7  #89 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #89 (line in Coconut source)

                return _coconut_tail_call_of(addAttribute)(("style", "text-align: right;"), cell)  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                _coconut_match_set_name_cell = _coconut_sentinel  #90 (line in Coconut source)
                cell = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, DefaultAlignedCol):  #90 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is DefaultAlignedCol and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, DefaultAlignedCol, 'DefaultAlignedCol', 0)  #90 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_10  #90 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #90 (line in Coconut source)

                return cell  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _aligned:', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




_nl: Html = htmlRaw("\n")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _row(tag: str, alignments: T.List[ColAlignment], cells: T.List[Html]) -> Html:  #96 (line in Coconut source)
    return _coconut_tail_call_of(htmlBlock)("tr", mconcat([_nl, *(  #97 (line in Coconut source)
        mappend(_aligned(alignment, htmlInline(tag, cell)), _nl) for alignment, cell in zip(alignments, cells))]))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #96 (line in Coconut source)


@instance(Html)  #102 (line in Coconut source)
class _HtmlPipeTable():  #103 (line in Coconut source)
    @staticmethod  #104 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def __pipeTable__(alignments: T.List[ColAlignment], headers: T.List[Html], rows: T.List[T.List[Html]]) -> Html:  #105 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)("table", mconcat([  #106 (line in Coconut source)
            _nl,  #107 (line in Coconut source)
            *([htmlBlock("thead", mappend(_nl, _row("th", alignments, headers))),] if headers else []),  #108 (line in Coconut source)
            *([htmlBlock("tbody", mconcat([_nl, *map(_coconut_partial(_row, "td", alignments), rows)])),] if rows else [])]))  #109 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #106 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #113 (line in Coconut source)

@do  #113 (line in Coconut source)
async def _between_pipes(p: Parsec[_coconut_typevar_A_0]) -> Parsec[T.List[_coconut_typevar_A_0]]:  #114 (line in Coconut source)
    """All of the ps of a line, with at least one "|"."""  #115 (line in Coconut source)
    piped = await option(False, symbol("|").__fmap__(const(True)))  #116 (line in Coconut source)
    found = await many(try_(p.__bind__(lambda x: symbol("|").__fmap__(const(x)))))  #117 (line in Coconut source)
    await skipSpaces  #118 (line in Coconut source)
    last = await option([], p.__fmap__(lambda x: [x,]))  #119 (line in Coconut source)
    await guard_(found or piped and last)  #120 (line in Coconut source)
    await atLineEnd  #121 (line in Coconut source)
    return pure(found + last)  #122 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between_pipes)  #113 (line in Coconut source)


_cell: Parsec[T.List[Tok]] = many1(  #125 (line in Coconut source)
    try_(symbol("\\").__bind__(lambda _: symbol("|"))).__alt__(  #127 (line in Coconut source)
        satisfyTok(lambda tok: tok.tokContents != "|" and not (isinstance)(tok.tokType, LineEnd)))  #128 (line in Coconut source)
    ).__alt__(lookAhead(symbol("|")).__fmap__(const([])))  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)

_cells: Parsec[T.List[T.List[Tok]]] = try_(_between_pipes(_cell))  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


@lazy  #135 (line in Coconut source)
@do  #136 (line in Coconut source)
async def _divider() -> Parsec[ColAlignment]:  #137 (line in Coconut source)
    await skipSpaces  #138 (line in Coconut source)
    left = await option(False, symbol(":").__fmap__(const(True)))  #139 (line in Coconut source)
    await many1(symbol("-"))  #140 (line in Coconut source)
    right = await option(False, symbol(":").__fmap__(const(True)))  #141 (line in Coconut source)
    await skipSpaces  #142 (line in Coconut source)
    return pure(  #143 (line in Coconut source)
        CenterAlignedCol() if left and right else LeftAlignedCol() if left  #144 (line in Coconut source)
        else RightAlignedCol() if right else DefaultAlignedCol())  #145 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divider)  #135 (line in Coconut source)


_dividers: Parsec[T.List[ColAlignment]] = try_(_between_pipes(try_(_divider)))  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


@lazy  #152 (line in Coconut source)
@do  #153 (line in Coconut source)
async def _start() -> BlockParser[BlockStartResult]:  #154 (line in Coconut source)
    st = await getState  #155 (line in Coconut source)
    before, *rest = st.nodeStack  #156 (line in Coconut source)
    await guard_(bspec(before).blockParagraph)  #157 (line in Coconut source)
    await nonindentSpaces  #158 (line in Coconut source)
    pos = await getPosition  #159 (line in Coconut source)
    alignments = await _dividers  #160 (line in Coconut source)
    lines = before.rootLabel.blockLines  #161 (line in Coconut source)
    _coconut_case_match_to_0 = runParser(_cells, st, "", lines[0] if len(lines) == 1 else [])  #162 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #163 (line in Coconut source)
    if TYPE_CHECKING:  #163 (line in Coconut source)
        _coconut_match_set_name_cells = _coconut_sentinel  #163 (line in Coconut source)
        cells = _coconut_sentinel  #163 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #163 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #163 (line in Coconut source)
            _coconut_match_set_name_cells = _coconut_match_temp_12[0]  #163 (line in Coconut source)
            _coconut_case_match_check_0 = True  #163 (line in Coconut source)
    if _coconut_case_match_check_0:  #163 (line in Coconut source)
        cells = _coconut_match_set_name_cells  #163 (line in Coconut source)
    if _coconut_case_match_check_0 and not (len(cells) == len(alignments)):  #163 (line in Coconut source)
        _coconut_case_match_check_0 = False  #163 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            assert len(cells) == len(alignments)  #163 (line in Coconut source)
        await _modify(nodeStack=rest)  #164 (line in Coconut source)
        node = _new_node(pipeTableBlockSpec, pos, blockData=PipeTableData(alignments, cells))  #165 (line in Coconut source)
        await addNodeToStack(_with_data(  #166 (line in Coconut source)
            node,  #167 (line in Coconut source)
            blockStartPos=[*before.rootLabel.blockStartPos, pos],  #168 (line in Coconut source)
            blockAttributes=before.rootLabel.blockAttributes))  #169 (line in Coconut source)
        return pure(BlockStartMatch())  #171 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #172 (line in Coconut source)
        return parserZero  #173 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #152 (line in Coconut source)


@do  #176 (line in Coconut source)
async def _continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #177 (line in Coconut source)
    await nonindentSpaces  #178 (line in Coconut source)
    await notFollowedBy(blankLine)  #179 (line in Coconut source)
    pos = await getPosition  #180 (line in Coconut source)
    table: PipeTableData = node.rootLabel.blockData  #181 (line in Coconut source)
    columns = len(table.pipeTableHeaders)  #182 (line in Coconut source)
    row = (await _cells)[:columns]  #183 (line in Coconut source)
# (a table could be made much larger than its source is)
    await guard_(table.pipeTableMissing <= 200000)  #185 (line in Coconut source)
    return pure((pos, _with_data(node, blockData=table._replace(  #186 (line in Coconut source)
        pipeTableRows=(row, *table.pipeTableRows), pipeTableMissing=table.pipeTableMissing + columns - len(row)))))  #187 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #176 (line in Coconut source)


@do  #191 (line in Coconut source)
async def _render(node: BlockNode) -> BlockParser[T.Any]:  #192 (line in Coconut source)
    output = await getBlockOutput  #193 (line in Coconut source)
    table: PipeTableData = node.rootLabel.blockData  #194 (line in Coconut source)
    headers = [await runInlineParser(cell) for cell in table.pipeTableHeaders]  #195 (line in Coconut source)
    padded = [row + [[],] * (len(headers) - len(row)) for row in reversed(table.pipeTableRows)]  #196 (line in Coconut source)
    rows = [await mapM(runInlineParser, row) for row in padded]  #197 (line in Coconut source)
    return pure(pipeTable(output, table.pipeTableAlignments, headers, rows))  #198 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #191 (line in Coconut source)


def _can_start(_indent: int, kind: TokType) -> bool:  #201 (line in Coconut source)
    return kind in (Symbol("|"), Symbol(":"), Symbol("-"))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_start)  #201 (line in Coconut source)


pipeTableBlockSpec = BlockSpec(  #204 (line in Coconut source)
    "PipeTable", try_(_start), _render, _can_start, blockContinue=lambda node: try_(_continue(node)))  #205 (line in Coconut source)

#: pipeTableSpec :: (Monad m, IsBlock il bl, IsInline il, HasPipeTable il bl) => SyntaxSpec m il bl
pipeTableSpec = SyntaxSpec(syntaxBlockSpecs=[pipeTableBlockSpec,])  #209 (line in Coconut source)


__all__ = [  #212 (line in Coconut source)
    "ColAlignment",  #213 (line in Coconut source)
    "PipeTableData",  #214 (line in Coconut source)
    "pipeTable",  #215 (line in Coconut source)
    "pipeTableBlockSpec",  #216 (line in Coconut source)
    "pipeTableSpec",  #217 (line in Coconut source)
    "LeftAlignedCol",  #218 (line in Coconut source)
    "CenterAlignedCol",  #219 (line in Coconut source)
    "RightAlignedCol",  #220 (line in Coconut source)
    "DefaultAlignedCol"]  #221 (line in Coconut source)
