#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a546e29

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Haskell/Exts/SrcLoc.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Haskell.Exts.SrcLoc: places in a source, which the nodes of a syntax
tree are annotated with.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import Foldable  #8 (line in Coconut source)
from prelude.base.deriving import Functor  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import Traversable  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.show import ShowS  #9 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.show import showParen  #9 (line in Coconut source)
from prelude.base.show import showString  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.typevars import TypeForm  #11 (line in Coconut source)




# Places:


@deriving(Ord)  #24 (line in Coconut source)
class SrcLoc(_coconut.NamedTuple("SrcLoc", [("srcFilename", 'str'), ("srcLine", 'int'), ("srcColumn", 'int')])):  #25 (line in Coconut source)
    """
    data SrcLoc = SrcLoc
        { srcFilename :: String, srcLine :: Int, srcColumn :: Int }
    -- a single position in the source
    """  #30 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('srcFilename', 'srcLine', 'srcColumn')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        srcFilename: str  #25 (line in Coconut source)
        srcLine: int  #25 (line in Coconut source)
        srcColumn: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (srcFilename, srcLine, srcColumn,) = _coconut.data_field_getters(3)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    @_coconut_tco  #32 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #32 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(d, "SrcLoc", self)  #32 (line in Coconut source)


    #: noLoc :: SrcLoc

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('srcFilename', 'srcLine', 'srcColumn'))  #32 (line in Coconut source)

noLoc = SrcLoc("", -1, -1)  #36 (line in Coconut source)


@deriving(Ord)  #39 (line in Coconut source)
class SrcSpan(_coconut.NamedTuple("SrcSpan", [("srcSpanFilename", 'str'), ("srcSpanStartLine", 'int'), ("srcSpanStartColumn", 'int'), ("srcSpanEndLine", 'int'), ("srcSpanEndColumn", 'int')])):  #40 (line in Coconut source)
    """
    data SrcSpan = SrcSpan
        { srcSpanFilename :: String
        , srcSpanStartLine, srcSpanStartColumn :: Int
        , srcSpanEndLine, srcSpanEndColumn :: Int
        }
    -- a portion of the source, spanning one or more lines and zero or more
    --  columns
    """  #55 (line in Coconut source)

    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('srcSpanFilename', 'srcSpanStartLine', 'srcSpanStartColumn', 'srcSpanEndLine', 'srcSpanEndColumn')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        srcSpanFilename: str  #40 (line in Coconut source)
        srcSpanStartLine: int  #40 (line in Coconut source)
        srcSpanStartColumn: int  #40 (line in Coconut source)
        srcSpanEndLine: int  #40 (line in Coconut source)
        srcSpanEndColumn: int  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (srcSpanFilename, srcSpanStartLine, srcSpanStartColumn, srcSpanEndLine, srcSpanEndColumn,) = _coconut.data_field_getters(5)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

    @_coconut_tco  #57 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #57 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(d, "SrcSpan", self)  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('srcSpanFilename', 'srcSpanStartLine', 'srcSpanStartColumn', 'srcSpanEndLine', 'srcSpanEndColumn'))  #57 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def _shown(d: int, name: str, place: T.Any) -> ShowS:  #60 (line in Coconut source)
    _coconut_where_numbers_0 = [f"({n})" if n < 0 else str(n) for n in place[1:]]  #63 (line in Coconut source)


    return _coconut_tail_call_of(showParen)(d >= 11, showString(f"{name} {show(place[0])} {' '.join(_coconut_where_numbers_0)}"))  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #60 (line in Coconut source)


def srcSpanStart(x: SrcSpan) -> (_coconut.typing.Tuple[int, int]):  #66 (line in Coconut source)
    """
    srcSpanStart :: SrcSpan -> (Int, Int)
    -- the line and column where it starts
    """  #70 (line in Coconut source)
    return (x.srcSpanStartLine, x.srcSpanStartColumn)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(srcSpanStart)  #66 (line in Coconut source)


def srcSpanEnd(x: SrcSpan) -> (_coconut.typing.Tuple[int, int]):  #74 (line in Coconut source)
    """
    srcSpanEnd :: SrcSpan -> (Int, Int)
    """  #77 (line in Coconut source)
    return (x.srcSpanEndLine, x.srcSpanEndColumn)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(srcSpanEnd)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def mkSrcSpan(start: SrcLoc, end: SrcLoc) -> SrcSpan:  #81 (line in Coconut source)
    """
    mkSrcSpan :: SrcLoc -> SrcLoc -> SrcSpan
    -- what's between two places
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(SrcSpan)(*start, end.srcLine, end.srcColumn)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSrcSpan)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def mergeSrcSpan(a: SrcSpan, b: SrcSpan) -> SrcSpan:  #89 (line in Coconut source)
    """
    mergeSrcSpan :: SrcSpan -> SrcSpan -> SrcSpan
    -- from the start of the first to the end of the second, in the same file
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(SrcSpan)(a[0], *min(a[1:3], b[1:3]), *max(a[3:], b[3:]))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeSrcSpan)  #89 (line in Coconut source)


def isNullSpan(x: SrcSpan) -> bool:  #97 (line in Coconut source)
    """
    isNullSpan :: SrcSpan -> Bool
    -- does it start and end at the same place?
    """  #101 (line in Coconut source)
    return spanSize(x) == (0, 0)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNullSpan)  #97 (line in Coconut source)


def spanSize(x: SrcSpan) -> (_coconut.typing.Tuple[int, int]):  #105 (line in Coconut source)
    """
    spanSize :: SrcSpan -> (Int, Int)
    """  #108 (line in Coconut source)
    return (  #109 (line in Coconut source)
        x.srcSpanEndLine - x.srcSpanStartLine,  #110 (line in Coconut source)
        max(0, x.srcSpanEndColumn - x.srcSpanStartColumn))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanSize)  #105 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #116 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    class _coconut_data_fields_Loc(_coconut.typing.Tuple['SrcSpan', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __match_args__ = ('loc', 'unLoc')  #116 (line in Coconut source)
        def __new__(cls, loc: 'SrcSpan', unLoc: '_coconut_typevar_A_0'):  #116 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #116 (line in Coconut source)
        @_coconut.property  #116 (line in Coconut source)
        def loc(self) -> 'SrcSpan':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
        @_coconut.property  #116 (line in Coconut source)
        def unLoc(self) -> '_coconut_typevar_A_0':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    class _coconut_data_fields_Loc(_coconut.NamedTuple("Loc", [("loc", 'SrcSpan'), ("unLoc", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __slots__ = ()  #116 (line in Coconut source)
@deriving(Ord, Functor, Foldable, Traversable)  #115 (line in Coconut source)
class Loc(_coconut_data_fields_Loc[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
    """
    data Loc a = Loc { loc :: SrcSpan, unLoc :: a }
    -- something located in the source
    """  #120 (line in Coconut source)

    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('loc', 'unLoc')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        loc: SrcSpan  #116 (line in Coconut source)
        unLoc: _coconut_typevar_A_0  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (loc, unLoc,) = _coconut.data_field_getters(2)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    __record_syntax__ = True  #122 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('loc', 'unLoc'))  #122 (line in Coconut source)

@deriving(Ord)  #125 (line in Coconut source)
class SrcSpanInfo(_coconut.NamedTuple("SrcSpanInfo", [("srcInfoSpan", 'SrcSpan'), ("srcInfoPoints", '_coconut.typing.Sequence[SrcSpan]')])):  #126 (line in Coconut source)
    """
    data SrcSpanInfo = SrcSpanInfo
        { srcInfoSpan :: SrcSpan, srcInfoPoints :: [SrcSpan] }
    -- a portion of the source, and where some things within it are, such as
    --  the keywords and brackets of a declaration
    """  #132 (line in Coconut source)

    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('srcInfoSpan', 'srcInfoPoints')  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        srcInfoSpan: SrcSpan  #126 (line in Coconut source)
        srcInfoPoints: _coconut.typing.Sequence[SrcSpan]  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (srcInfoSpan, srcInfoPoints,) = _coconut.data_field_getters(2)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)

    @_coconut_tco  #134 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #134 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d >= 11, showString(  #134 (line in Coconut source)
            "SrcSpanInfo {srcInfoSpan = "  #135 (line in Coconut source)
            + show(self.srcInfoSpan)  #136 (line in Coconut source)
            + ", srcInfoPoints = "  #137 (line in Coconut source)
            + show([*self.srcInfoPoints,])  #138 (line in Coconut source)
            + "}"))  #139 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('srcInfoSpan', 'srcInfoPoints'))  #134 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def noInfoSpan(x: SrcSpan) -> SrcSpanInfo:  #143 (line in Coconut source)
    """
    noInfoSpan :: SrcSpan -> SrcSpanInfo
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(SrcSpanInfo)(x, [])  #147 (line in Coconut source)


#: noSrcSpan :: SrcSpanInfo
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noInfoSpan)  #143 (line in Coconut source)


noSrcSpan = noInfoSpan(mkSrcSpan(noLoc, noLoc))  #151 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def infoSpan(x: SrcSpan, points: _coconut.typing.Sequence[SrcSpan]) -> SrcSpanInfo:  #154 (line in Coconut source)
    """
    infoSpan :: SrcSpan -> [SrcSpan] -> SrcSpanInfo
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(SrcSpanInfo)(x, points)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infoSpan)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def combSpanInfo(a: SrcSpanInfo, b: SrcSpanInfo) -> SrcSpanInfo:  #161 (line in Coconut source)
    """
    combSpanInfo :: SrcSpanInfo -> SrcSpanInfo -> SrcSpanInfo
    -- what spans both, without what's known about places within them
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(SrcSpanInfo)(mergeSrcSpan(a.srcInfoSpan, b.srcInfoSpan), [])  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(combSpanInfo)  #161 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def combSpanMaybe(a: SrcSpanInfo, b: Maybe[SrcSpanInfo]) -> SrcSpanInfo:  #169 (line in Coconut source)
    """
    combSpanMaybe :: SrcSpanInfo -> Maybe SrcSpanInfo -> SrcSpanInfo
    -- like <+?>, but it keeps the places within both
    """  #173 (line in Coconut source)
    _coconut_case_match_to_0 = b  #174 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #175 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #175 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #175 (line in Coconut source)
            _coconut_case_match_check_0 = True  #175 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
        return a  #175 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #176 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #176 (line in Coconut source)
            c = _coconut.unmatched  #176 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #176 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #176 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_1[0]  #176 (line in Coconut source)
                _coconut_case_match_check_0 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_0:  #176 (line in Coconut source)
            c = _coconut_match_set_name_c  #176 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #176 (line in Coconut source)
            return _coconut_tail_call_of(SrcSpanInfo)(  #176 (line in Coconut source)
                mergeSrcSpan(a.srcInfoSpan, c.srcInfoSpan),  #177 (line in Coconut source)
                [*a.srcInfoPoints, *c.srcInfoPoints])  #178 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #174 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #174 (line in Coconut source)
                _coconut.match_already_handled()  #174 (line in Coconut source)
            else:  #174 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #174 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #174 (line in Coconut source)

    raise _coconut_MatchError('match b:', _coconut_case_match_to_0)  #174 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(combSpanMaybe)  #169 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _coconut_op_U3c_U2b_U2b_U3e(a: SrcSpanInfo, b: SrcSpanInfo) -> SrcSpanInfo:  #182 (line in Coconut source)
    """
    (<++>) :: SrcSpanInfo -> SrcSpanInfo -> SrcSpanInfo
    -- combSpanInfo
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(combSpanInfo)(a, b)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U2b_U3e)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _coconut_op_U3c_U2b_U3f_U3e(a: SrcSpanInfo, b: Maybe[SrcSpanInfo]) -> SrcSpanInfo:  #190 (line in Coconut source)
    """
    (<+?>) :: SrcSpanInfo -> Maybe SrcSpanInfo -> SrcSpanInfo
    -- with the second one, if there is one
    """  #194 (line in Coconut source)
    _coconut_case_match_to_1 = b  #195 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #196 (line in Coconut source)
    if TYPE_CHECKING:  #196 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #196 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #196 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #196 (line in Coconut source)
            _coconut_case_match_check_1 = True  #196 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #196 (line in Coconut source)
        return a  #196 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #197 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #197 (line in Coconut source)
            c = _coconut.unmatched  #197 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #197 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #197 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #197 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_3[0]  #197 (line in Coconut source)
                _coconut_case_match_check_1 = True  #197 (line in Coconut source)
        if _coconut_case_match_check_1:  #197 (line in Coconut source)
            c = _coconut_match_set_name_c  #197 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #197 (line in Coconut source)
            return _coconut_tail_call_of(combSpanInfo)(a, c)  #197 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #195 (line in Coconut source)
        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #195 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #195 (line in Coconut source)
                _coconut.match_already_handled()  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #195 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #195 (line in Coconut source)

    raise _coconut_MatchError('match b:', _coconut_case_match_to_1)  #195 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3f_U3e)  #190 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _coconut_op_U3c_U3f_U2b_U3e(a: Maybe[SrcSpanInfo], b: SrcSpanInfo) -> SrcSpanInfo:  #200 (line in Coconut source)
    """
    (<?+>) :: Maybe SrcSpanInfo -> SrcSpanInfo -> SrcSpanInfo
    """  #203 (line in Coconut source)
    _coconut_case_match_to_2 = a  #204 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #205 (line in Coconut source)
    if TYPE_CHECKING:  #205 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #205 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #205 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #205 (line in Coconut source)
            _coconut_case_match_check_2 = True  #205 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #205 (line in Coconut source)
        return b  #205 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #206 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #206 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #206 (line in Coconut source)
            c = _coconut.unmatched  #206 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #206 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #206 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_5[0]  #206 (line in Coconut source)
                _coconut_case_match_check_2 = True  #206 (line in Coconut source)
        if _coconut_case_match_check_2:  #206 (line in Coconut source)
            c = _coconut_match_set_name_c  #206 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #206 (line in Coconut source)
            return _coconut_tail_call_of(combSpanInfo)(c, b)  #206 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #204 (line in Coconut source)
        if TYPE_CHECKING:  #204 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #204 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #204 (line in Coconut source)
                _coconut.match_already_handled()  #204 (line in Coconut source)
            else:  #204 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #204 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #204 (line in Coconut source)

    raise _coconut_MatchError('match a:', _coconut_case_match_to_2)  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3f_U2b_U3e)  #200 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _coconut_op_U3c_U2a_U2a(a: SrcSpanInfo, points: _coconut.typing.Sequence[SrcSpan]) -> SrcSpanInfo:  #209 (line in Coconut source)
    """
    (<**) :: SrcSpanInfo -> [SrcSpan] -> SrcSpanInfo
    -- with more places within it
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(SrcSpanInfo)(a.srcInfoSpan, [*a.srcInfoPoints, *points])  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U2a)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _coconut_op_U3c_U5e_U5e_U3e(a: SrcSpan, b: SrcSpan) -> SrcSpanInfo:  #217 (line in Coconut source)
    """
    (<^^>) :: SrcSpan -> SrcSpan -> SrcSpanInfo
    -- what spans both
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(SrcSpanInfo)(mergeSrcSpan(a, b), [])  #222 (line in Coconut source)


# Any kind of place:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U5e_U5e_U3e)  #217 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def toSrcInfo(tp: TypeForm[_coconut_typevar_S_0], start: SrcLoc, points: _coconut.typing.Sequence[SrcSpan], end: SrcLoc) -> _coconut_typevar_S_0:  #228 (line in Coconut source)
    """
    class SrcInfo si where
        toSrcInfo :: SrcLoc -> [SrcSpan] -> SrcLoc -> si
    -- the type to make comes first: SrcLoc, SrcSpan, or SrcSpanInfo
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(fromSrcInfo)(tp, SrcSpanInfo(mkSrcSpan(start, end), points))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSrcInfo)  #228 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #237 (line in Coconut source)

def fromSrcInfo(tp: TypeForm[_coconut_typevar_S_1], x: SrcSpanInfo) -> _coconut_typevar_S_1:  #237 (line in Coconut source)
    """
    class SrcInfo si where
        fromSrcInfo :: SrcSpanInfo -> si
    -- the type to make comes first
    """  #242 (line in Coconut source)
    return T.cast(T.Any, (  #243 (line in Coconut source)
        getPointLoc(x) if tp is SrcLoc  #244 (line in Coconut source)
        else x.srcInfoSpan if tp is SrcSpan  #245 (line in Coconut source)
        else x))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSrcInfo)  #237 (line in Coconut source)


if TYPE_CHECKING:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def getPointLoc(x: _coconut.typing.Union[SrcLoc, SrcSpan, SrcSpanInfo]) -> SrcLoc:  #250 (line in Coconut source)
        """
    class SrcInfo si where
        getPointLoc :: si -> SrcLoc
    -- where it starts
    """  #250 (line in Coconut source)

        if _coconut.isinstance(x, SrcSpanInfo):  #257 (line in Coconut source)
            _coconut_case_x_0 = x.srcInfoSpan  #257 (line in Coconut source)
            return getPointLoc(_coconut_case_x_0)  #257 (line in Coconut source)
        if _coconut.isinstance(x, SrcSpan):  #258 (line in Coconut source)
            name = x.srcSpanFilename  #258 (line in Coconut source)
            line = x.srcSpanStartLine  #258 (line in Coconut source)
            column = x.srcSpanStartColumn  #258 (line in Coconut source)
            return SrcLoc(name, line, column)  #258 (line in Coconut source)
        if _coconut.isinstance(x, SrcLoc):  #259 (line in Coconut source)
            _coconut_case_x_1 = x  #259 (line in Coconut source)
            return _coconut_case_x_1  #259 (line in Coconut source)


        raise _coconut.NotImplementedError  #250 (line in Coconut source)
else:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[SrcLoc, SrcSpan, SrcSpanInfo]', "return": 'SrcLoc'})  #250 (line in Coconut source)
    def getPointLoc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
        """
    class SrcInfo si where
        getPointLoc :: si -> SrcLoc
    -- where it starts
    """  #250 (line in Coconut source)
        while True:  #250 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #250 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
            if not _coconut_match_check_0:  #257 (line in Coconut source)
                if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #257 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, SrcSpanInfo if TYPE_CHECKING or _coconut_type(SrcSpanInfo) is _coconut_type else _coconut_checkable(SrcSpanInfo)):  #257 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, SrcSpanInfo, 'SrcSpanInfo', 2)  #257 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #257 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #257 (line in Coconut source)
                            if not _coconut_match_kwargs:  #257 (line in Coconut source)
                                _coconut_match_check_0 = True  #257 (line in Coconut source)
                if _coconut_match_check_0:  #257 (line in Coconut source)
                    x = _coconut_match_set_name_x  #257 (line in Coconut source)

                    try:  #257 (line in Coconut source)
                        _coconut_tre_check_0 = getPointLoc is _coconut_recursive_func_0  #257 (line in Coconut source)
                    except _coconut.NameError:  #257 (line in Coconut source)
                        _coconut_tre_check_0 = False  #257 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #257 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #257 (line in Coconut source)
                        continue  #257 (line in Coconut source)
                    else:  #257 (line in Coconut source)
                        return _coconut_tail_call_of(getPointLoc)(x)  #257 (line in Coconut source)


            if not _coconut_match_check_0:  #258 (line in Coconut source)
                if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #258 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, SrcSpan if TYPE_CHECKING or _coconut_type(SrcSpan) is _coconut_type else _coconut_checkable(SrcSpan)):  #258 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, SrcSpan, 'SrcSpan', 5)  #258 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #258 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_9[0]  #258 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_9[1]  #258 (line in Coconut source)
                            _coconut_match_set_name_column = _coconut_match_temp_9[2]  #258 (line in Coconut source)
                            if not _coconut_match_kwargs:  #258 (line in Coconut source)
                                _coconut_match_check_0 = True  #258 (line in Coconut source)
                if _coconut_match_check_0:  #258 (line in Coconut source)
                    name = _coconut_match_set_name_name  #258 (line in Coconut source)
                    line = _coconut_match_set_name_line  #258 (line in Coconut source)
                    column = _coconut_match_set_name_column  #258 (line in Coconut source)

                    return _coconut_tail_call_of(SrcLoc)(name, line, column)  #258 (line in Coconut source)

            if not _coconut_match_check_0:  #259 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #259 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, SrcLoc):  #259 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_0 = True  #259 (line in Coconut source)
                if _coconut_match_check_0:  #259 (line in Coconut source)
                    x = _coconut_match_set_name_x  #259 (line in Coconut source)

                    return x  #259 (line in Coconut source)



            if _coconut_match_check_0 is False:  #250 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def getPointLoc', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)
            return None  #250 (line in Coconut source)

    _coconut_recursive_func_0 = getPointLoc  #250 (line in Coconut source)



def fileName(x: _coconut.typing.Union[SrcLoc, SrcSpan, SrcSpanInfo]) -> str:  #262 (line in Coconut source)
    """
    class SrcInfo si where
        fileName :: si -> String
    """  #266 (line in Coconut source)
    return getPointLoc(x).srcFilename  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileName)  #262 (line in Coconut source)


def startLine(x: _coconut.typing.Union[SrcLoc, SrcSpan, SrcSpanInfo]) -> int:  #270 (line in Coconut source)
    """
    class SrcInfo si where
        startLine :: si -> Int
    """  #274 (line in Coconut source)
    return getPointLoc(x).srcLine  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startLine)  #270 (line in Coconut source)


def startColumn(x: _coconut.typing.Union[SrcLoc, SrcSpan, SrcSpanInfo]) -> int:  #278 (line in Coconut source)
    """
    class SrcInfo si where
        startColumn :: si -> Int
    """  #282 (line in Coconut source)
    return getPointLoc(x).srcColumn  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startColumn)  #278 (line in Coconut source)


__all__ = [  #286 (line in Coconut source)
    "combSpanInfo",  #287 (line in Coconut source)
    "combSpanMaybe",  #288 (line in Coconut source)
    "fileName",  #289 (line in Coconut source)
    "fromSrcInfo",  #290 (line in Coconut source)
    "getPointLoc",  #291 (line in Coconut source)
    "infoSpan",  #292 (line in Coconut source)
    "isNullSpan",  #293 (line in Coconut source)
    "Loc",  #294 (line in Coconut source)
    "mergeSrcSpan",  #295 (line in Coconut source)
    "mkSrcSpan",  #296 (line in Coconut source)
    "noInfoSpan",  #297 (line in Coconut source)
    "noLoc",  #298 (line in Coconut source)
    "noSrcSpan",  #299 (line in Coconut source)
    "spanSize",  #300 (line in Coconut source)
    "SrcLoc",  #301 (line in Coconut source)
    "SrcSpan",  #302 (line in Coconut source)
    "srcSpanEnd",  #303 (line in Coconut source)
    "SrcSpanInfo",  #304 (line in Coconut source)
    "srcSpanStart",  #305 (line in Coconut source)
    "startColumn",  #306 (line in Coconut source)
    "startLine",  #307 (line in Coconut source)
    "toSrcInfo", "_coconut_op_U3c_U5e_U5e_U3e", "_coconut_op_U3c_U2b_U2b_U3e", "_coconut_op_U3c_U2b_U3f_U3e", "_coconut_op_U3c_U3f_U2b_U3e", "_coconut_op_U3c_U2a_U2a"]  #308 (line in Coconut source)
