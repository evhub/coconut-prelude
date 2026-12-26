#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x97e27b68

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/PipeTable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.PipeTable: GitHub's tables, whose cells have "|"s
between them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
from prelude.Text.Parsec import Parsec  #39 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #39 (line in Coconut source)
from prelude.Text.Parsec import getState  #39 (line in Coconut source)
from prelude.Text.Parsec import lazy  #39 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #39 (line in Coconut source)
from prelude.Text.Parsec import many  #39 (line in Coconut source)
from prelude.Text.Parsec import many1  #39 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #39 (line in Coconut source)
from prelude.Text.Parsec import option  #39 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #39 (line in Coconut source)
from prelude.Text.Parsec import runParser  #39 (line in Coconut source)
from prelude.Text.Parsec import try_  #39 (line in Coconut source)


class _coconut_union_ColAlignment(_coconut.union_base):  #55 (line in Coconut source)
    """
    data ColAlignment = LeftAlignedCol | CenterAlignedCol | RightAlignedCol | DefaultAlignedCol
    """  #58 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LeftAlignedCol], _coconut.typing.Type[CenterAlignedCol], _coconut.typing.Type[RightAlignedCol], _coconut.typing.Type[DefaultAlignedCol]], ...]]'  #55 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColAlignment]]'  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        _coconut_union_variants = ('LeftAlignedCol', 'CenterAlignedCol', 'RightAlignedCol', 'DefaultAlignedCol')  #55 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ColAlignment = _coconut.class_named(_coconut_py_str('ColAlignment'))(_coconut_union_ColAlignment)  #55 (line in Coconut source)
class LeftAlignedCol(_coconut_union_ColAlignment, _coconut.collections.namedtuple("LeftAlignedCol", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class CenterAlignedCol(_coconut_union_ColAlignment, _coconut.collections.namedtuple("CenterAlignedCol", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class RightAlignedCol(_coconut_union_ColAlignment, _coconut.collections.namedtuple("RightAlignedCol", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

class DefaultAlignedCol(_coconut_union_ColAlignment, _coconut.collections.namedtuple("DefaultAlignedCol", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)



if TYPE_CHECKING:  #55 (line in Coconut source)
    ColAlignment = LeftAlignedCol | CenterAlignedCol | RightAlignedCol | DefaultAlignedCol  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    _coconut_union_ColAlignment.__union_variants__ = (LeftAlignedCol, CenterAlignedCol, RightAlignedCol, DefaultAlignedCol)  #55 (line in Coconut source)
    _coconut_union_ColAlignment.__union__ = _coconut_union_ColAlignment  #55 (line in Coconut source)
    ColAlignment = _coconut_union_ColAlignment  #55 (line in Coconut source)

class PipeTableData(_coconut.NamedTuple("PipeTableData", [("pipeTableAlignments", 'T.List[ColAlignment]'), ("pipeTableHeaders", 'T.List[T.List[Tok]]'), ("pipeTableRows", 'T.Tuple[T.List[T.List[Tok]], ...]'), ("pipeTableMissing", 'int')])):  #65 (line in Coconut source)
    """
    data PipeTableData = PipeTableData
      { pipeTableAlignments :: [ColAlignment]
      , pipeTableHeaders :: [[Tok]]
      , pipeTableRows :: [[[Tok]]]   -- with the last first
      , pipeTableMissing :: Int      -- how many cells the rows don't have
      }
    """  #78 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('pipeTableAlignments', 'pipeTableHeaders', 'pipeTableRows', 'pipeTableMissing')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        pipeTableAlignments: T.List[ColAlignment]  #65 (line in Coconut source)
        pipeTableHeaders: T.List[T.List[Tok]]  #65 (line in Coconut source)
        pipeTableRows: T.Tuple[T.List[T.List[Tok]], ...]  #65 (line in Coconut source)
        pipeTableMissing: int  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pipeTableAlignments, pipeTableHeaders, pipeTableRows, pipeTableMissing,) = _coconut.data_field_getters(4)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    def __new__(cls,  #65 (line in Coconut source)
        pipeTableAlignments: T.List[ColAlignment],  #66 (line in Coconut source)
        pipeTableHeaders: T.List[T.List[Tok]],  #67 (line in Coconut source)
        pipeTableRows: T.Tuple[T.List[T.List[Tok]], ...]=(),  #68 (line in Coconut source)
        pipeTableMissing: int=0):  #69 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pipeTableAlignments, pipeTableHeaders, pipeTableRows, pipeTableMissing))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #65 (line in Coconut source)
        _field_defaults = {"pipeTableRows": __new__.__defaults__[0], "pipeTableMissing": __new__.__defaults__[1]}  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pipeTableAlignments', 'pipeTableHeaders', 'pipeTableRows', 'pipeTableMissing'))  #65 (line in Coconut source)

@overloaded  #81 (line in Coconut source)
@_coconut_tco  #82 (line in Coconut source)
def pipeTable(  #82 (line in Coconut source)
    tp: T.Any,  #83 (line in Coconut source)
    alignments: T.List[ColAlignment],  #84 (line in Coconut source)
    headers: T.List[T.Any],  #85 (line in Coconut source)
    rows: T.List[T.List[T.Any]]  #86 (line in Coconut source)
    ) -> T.Any:  #87 (line in Coconut source)
    """
    pipeTable :: HasPipeTable il bl => [ColAlignment] -> [il] -> [[il]] -> bl
    -- first, it's given the type of the result, which implements this with a
    --  static method __pipeTable__
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasPipeTable", tp)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pipeTable)  #81 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def _aligned(alignment: ColAlignment, cell: Html) -> Html:  #96 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #96 (line in Coconut source)
            if _coconut.isinstance(alignment, LeftAlignedCol) or _coconut.isinstance(alignment, CenterAlignedCol) or _coconut.isinstance(alignment, RightAlignedCol) or _coconut.isinstance(alignment, DefaultAlignedCol):  #96 (line in Coconut source)
                pass  #96 (line in Coconut source)
            else:  #96 (line in Coconut source)
                _coconut.match_must_be_total(alignment)  #96 (line in Coconut source)
        if _coconut.isinstance(alignment, LeftAlignedCol):  #98 (line in Coconut source)
            return addAttribute(("style", "text-align: left;"), cell)  #98 (line in Coconut source)
        if _coconut.isinstance(alignment, CenterAlignedCol):  #99 (line in Coconut source)
            return addAttribute(("style", "text-align: center;"), cell)  #99 (line in Coconut source)
        if _coconut.isinstance(alignment, RightAlignedCol):  #100 (line in Coconut source)
            return addAttribute(("style", "text-align: right;"), cell)  #100 (line in Coconut source)
        if _coconut.isinstance(alignment, DefaultAlignedCol):  #101 (line in Coconut source)
            return cell  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('1 alignment, cell', {"alignment": 'ColAlignment', "cell": 'Html', "return": 'Html'})  #96 (line in Coconut source)
    def _aligned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #96 (line in Coconut source)
        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #98 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, LeftAlignedCol):  #98 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is LeftAlignedCol and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, LeftAlignedCol, 'LeftAlignedCol', 0)  #98 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_1  #98 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #98 (line in Coconut source)

                return _coconut_tail_call_of(addAttribute)(("style", "text-align: left;"), cell)  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, CenterAlignedCol):  #99 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is CenterAlignedCol and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, CenterAlignedCol, 'CenterAlignedCol', 0)  #99 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_4  #99 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #99 (line in Coconut source)

                return _coconut_tail_call_of(addAttribute)(("style", "text-align: center;"), cell)  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, RightAlignedCol):  #100 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is RightAlignedCol and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, RightAlignedCol, 'RightAlignedCol', 0)  #100 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_7  #100 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #100 (line in Coconut source)

                return _coconut_tail_call_of(addAttribute)(("style", "text-align: right;"), cell)  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cell" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cell")  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, DefaultAlignedCol):  #101 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is DefaultAlignedCol and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, DefaultAlignedCol, 'DefaultAlignedCol', 0)  #101 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_10  #101 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #101 (line in Coconut source)

                return cell  #101 (line in Coconut source)



        if _coconut_match_check_0 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _aligned', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




_nl: Html = htmlRaw("\n")  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _row(tag: str, alignments: T.List[ColAlignment], cells: T.List[Html]) -> Html:  #107 (line in Coconut source)
    return _coconut_tail_call_of(htmlBlock)("tr", mconcat([_nl, *(  #108 (line in Coconut source)
        mappend(_aligned(alignment, htmlInline(tag, cell)), _nl)  #109 (line in Coconut source)
        for alignment, cell in zip(alignments, cells))]))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #107 (line in Coconut source)


@instance(Html)  #114 (line in Coconut source)
class _HtmlPipeTable():  #115 (line in Coconut source)
    @staticmethod  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def __pipeTable__(  #117 (line in Coconut source)
        alignments: T.List[ColAlignment],  #118 (line in Coconut source)
        headers: T.List[Html],  #119 (line in Coconut source)
        rows: T.List[T.List[Html]]  #120 (line in Coconut source)
        ) -> Html:  #121 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)("table", mconcat([  #122 (line in Coconut source)
            _nl, *(  #123 (line in Coconut source)
                [htmlBlock("thead", mappend(_nl, _row("th", alignments, headers))),]  #125 (line in Coconut source)
                if headers  #126 (line in Coconut source)
                else []), *(  #127 (line in Coconut source)
                [htmlBlock("tbody", mconcat([_nl, *map(_coconut_partial(_row, "td", alignments), rows)])),]  #130 (line in Coconut source)
                if rows  #131 (line in Coconut source)
                else [])]))  #132 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #122 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #138 (line in Coconut source)

@do  #137 (line in Coconut source)
async def _between_pipes(p: Parsec[_coconut_typevar_A_0]) -> Parsec[T.List[_coconut_typevar_A_0]]:  #138 (line in Coconut source)
    """All of the ps of a line, with at least one "|"."""  #139 (line in Coconut source)
    piped = await option(False, symbol("|").__fmap__(const(True)))  #140 (line in Coconut source)
    found = await many(try_(p.__bind__(lambda x: symbol("|").__fmap__(const(x)))))  #141 (line in Coconut source)
    await skipSpaces  #142 (line in Coconut source)
    last = await option([], p.__fmap__(lambda x: [x,]))  #143 (line in Coconut source)
    await guard_(found or piped and last)  #144 (line in Coconut source)
    await atLineEnd  #145 (line in Coconut source)
    return pure(found + last)  #146 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between_pipes)  #137 (line in Coconut source)


_cell: Parsec[T.List[Tok]] = many1(  #149 (line in Coconut source)
    # (a "|" with a backslash is only a "|")
    try_(symbol("\\").__bind__(lambda _: symbol("|"))).__alt__(  #151 (line in Coconut source)
        satisfyTok(  #152 (line in Coconut source)
            lambda tok: tok.tokContents != "|" and not (isinstance)(tok.tokType, LineEnd)))  #153 (line in Coconut source)
    ).__alt__(lookAhead(symbol("|")).__fmap__(const([])))  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)

_cells: Parsec[T.List[T.List[Tok]]] = try_(_between_pipes(_cell))  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)


@lazy  #161 (line in Coconut source)
@do  #162 (line in Coconut source)
async def _divider() -> Parsec[ColAlignment]:  #163 (line in Coconut source)
    await skipSpaces  #164 (line in Coconut source)
    left = await option(False, symbol(":").__fmap__(const(True)))  #165 (line in Coconut source)
    await many1(symbol("-"))  #166 (line in Coconut source)
    right = await option(False, symbol(":").__fmap__(const(True)))  #167 (line in Coconut source)
    await skipSpaces  #168 (line in Coconut source)
    return pure(  #169 (line in Coconut source)
        CenterAlignedCol() if left and right else LeftAlignedCol() if left  #170 (line in Coconut source)
        else RightAlignedCol() if right else DefaultAlignedCol())  #171 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divider)  #161 (line in Coconut source)


_dividers: Parsec[T.List[ColAlignment]] = try_(_between_pipes(try_(_divider)))  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


@lazy  #178 (line in Coconut source)
@do  #179 (line in Coconut source)
async def _start() -> BlockParser[BlockStartResult]:  #180 (line in Coconut source)
    st = await getState  #181 (line in Coconut source)
    before, *rest = st.nodeStack  #182 (line in Coconut source)
    await guard_(bspec(before).blockParagraph)  #183 (line in Coconut source)
    await nonindentSpaces  #184 (line in Coconut source)
    pos = await getPosition  #185 (line in Coconut source)
    alignments = await _dividers  #186 (line in Coconut source)
    lines = before.rootLabel.blockLines  #187 (line in Coconut source)
    _coconut_case_match_to_0 = runParser(_cells, st, "", lines[0] if len(lines) == 1 else [])  #188 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #189 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_match_set_name_cells = _coconut_sentinel  #189 (line in Coconut source)
        cells = _coconut_sentinel  #189 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #189 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #189 (line in Coconut source)
            _coconut_match_set_name_cells = _coconut_match_temp_12[0]  #189 (line in Coconut source)
            _coconut_case_match_check_0 = True  #189 (line in Coconut source)
    if _coconut_case_match_check_0:  #189 (line in Coconut source)
        cells = _coconut_match_set_name_cells  #189 (line in Coconut source)
    if _coconut_case_match_check_0 and not (len(cells) == len(alignments)):  #189 (line in Coconut source)
        _coconut_case_match_check_0 = False  #189 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #189 (line in Coconut source)
        if TYPE_CHECKING:  #189 (line in Coconut source)
            assert len(cells) == len(alignments)  #189 (line in Coconut source)
        await _modify(nodeStack=rest)  #190 (line in Coconut source)
        node = _new_node(  #191 (line in Coconut source)
            pipeTableBlockSpec, pos, blockData=PipeTableData(alignments, cells))  #192 (line in Coconut source)
        await addNodeToStack(_with_data(  #194 (line in Coconut source)
            node,  #195 (line in Coconut source)
            blockStartPos=[*before.rootLabel.blockStartPos, pos],  #196 (line in Coconut source)
            blockAttributes=before.rootLabel.blockAttributes))  #197 (line in Coconut source)
        return pure(BlockStartMatch())  #199 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #200 (line in Coconut source)
        return parserZero  #201 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #178 (line in Coconut source)


@do  #204 (line in Coconut source)
async def _continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #205 (line in Coconut source)
    await nonindentSpaces  #206 (line in Coconut source)
    await notFollowedBy(blankLine)  #207 (line in Coconut source)
    pos = await getPosition  #208 (line in Coconut source)
    table: PipeTableData = node.rootLabel.blockData  #209 (line in Coconut source)
    columns = len(table.pipeTableHeaders)  #210 (line in Coconut source)
    row = (await _cells)[:columns]  #211 (line in Coconut source)
    # (a table could be made much larger than its source is)
    await guard_(table.pipeTableMissing <= 200000)  #213 (line in Coconut source)
    return pure((pos, _with_data(node, blockData=table._replace(  #214 (line in Coconut source)
        pipeTableRows=(row, *table.pipeTableRows),  #215 (line in Coconut source)
        pipeTableMissing=table.pipeTableMissing + columns - len(row)))))  #216 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #204 (line in Coconut source)


@do  #220 (line in Coconut source)
async def _render(node: BlockNode) -> BlockParser[T.Any]:  #221 (line in Coconut source)
    output = await getBlockOutput  #222 (line in Coconut source)
    table: PipeTableData = node.rootLabel.blockData  #223 (line in Coconut source)
    headers = [await runInlineParser(cell) for cell in table.pipeTableHeaders]  #224 (line in Coconut source)
    padded = [  #225 (line in Coconut source)
        row + [[],] * (len(headers) - len(row)) for row in reversed(table.pipeTableRows)]  #226 (line in Coconut source)
    rows = [await mapM(runInlineParser, row) for row in padded]  #228 (line in Coconut source)
    return pure(pipeTable(output, table.pipeTableAlignments, headers, rows))  #229 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #220 (line in Coconut source)


def _can_start(_indent: int, kind: TokType) -> bool:  #232 (line in Coconut source)
    return kind in (  #232 (line in Coconut source)
        Symbol("|"), Symbol(":"), Symbol("-"))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_start)  #232 (line in Coconut source)


pipeTableBlockSpec = BlockSpec(  #237 (line in Coconut source)
    "PipeTable",  #238 (line in Coconut source)
    try_(_start),  #239 (line in Coconut source)
    _render,  #240 (line in Coconut source)
    _can_start,  #241 (line in Coconut source)
    blockContinue=lambda node: try_(_continue(node)))  #242 (line in Coconut source)

#: pipeTableSpec :: (Monad m, IsBlock il bl, IsInline il, HasPipeTable il bl) => SyntaxSpec m il bl
pipeTableSpec = SyntaxSpec(syntaxBlockSpecs=[pipeTableBlockSpec,])  #246 (line in Coconut source)


__all__ = [  #249 (line in Coconut source)
    "ColAlignment",  #250 (line in Coconut source)
    "PipeTableData",  #251 (line in Coconut source)
    "pipeTable",  #252 (line in Coconut source)
    "pipeTableBlockSpec",  #253 (line in Coconut source)
    "pipeTableSpec",  #254 (line in Coconut source)
    "LeftAlignedCol",  #255 (line in Coconut source)
    "CenterAlignedCol",  #256 (line in Coconut source)
    "RightAlignedCol",  #257 (line in Coconut source)
    "DefaultAlignedCol"]  #258 (line in Coconut source)
