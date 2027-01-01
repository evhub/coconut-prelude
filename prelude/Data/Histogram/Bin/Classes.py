#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7ae8cc6c

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Data/Histogram/Bin/Classes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Histogram.Bin.Classes: what a histogram's bins are, which is a function
from values to the indices of bins, and back to the middle of one.

A type of bins is a subclass of Bin, or of as many of the other classes here
as fit, which defines their dunder methods: __toIndex__, __fromIndex__, and
__nBins__ for any Bin. To be read, and made from other bins by convertBin, it
can have the static methods __readBin__(*args) and __convertBin__(b, *args),
which get its type's arguments.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import math as _math  #12 (line in Coconut source)
import sys as _sys  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.types import error  #17 (line in Coconut source)
from prelude.util import type_parts  #18 (line in Coconut source)

#: the index of values that are above every bin
_ABOVE: int = _sys.maxsize  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def _floored(x: T.Any) -> int:  #24 (line in Coconut source)
    """The index that a position is in, also if it's infinite or not a number, which are in no bin."""  #25 (line in Coconut source)
    if -_ABOVE < x < _ABOVE:  #26 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(x)  #26 (line in Coconut source)
    return _ABOVE if x > 0 else -1  #26 (line in Coconut source)


# Classes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floored)  #24 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
class Bin(_coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
    """
    class Bin b where
        type BinValue b                   -- A here
        toIndex   :: b -> BinValue b -> Int
        fromIndex :: b -> Int -> BinValue b
        nBins     :: b -> Int
        inRange   :: b -> BinValue b -> Bool
    -- toIndex b (fromIndex b i) is i, and a value that's in no bin has an
    --  index that's negative, or not less than nBins b
    """  #42 (line in Coconut source)

    def __toIndex__(self, x: _coconut_typevar_A_0) -> int:  #44 (line in Coconut source)
        raise NotImplementedError("toIndex")  #45 (line in Coconut source)


    def __fromIndex__(self, i: int) -> _coconut_typevar_A_0:  #47 (line in Coconut source)
        raise NotImplementedError("fromIndex")  #48 (line in Coconut source)


    def __nBins__(self) -> int:  #50 (line in Coconut source)
        raise NotImplementedError("nBins")  #51 (line in Coconut source)


    def __inRange__(self, x: _coconut_typevar_A_0) -> bool:  #53 (line in Coconut source)
        return 0 <= self.__toIndex__(x) < self.__nBins__()  #53 (line in Coconut source)


    def __binEq__(self, other: T.Any) -> bool:  #55 (line in Coconut source)
        return self == other  #55 (line in Coconut source)


    @classmethod  #57 (line in Coconut source)
    def __readsAs__(cls, *args: T.Any) -> T.Any:  #58 (line in Coconut source)
        from prelude.Text.ParserCombinators.ReadPrec import readPrec_to_S  #59 (line in Coconut source)
        return lambda s: readPrec_to_S(T.cast(T.Any, cls).__readBin__(*args), 0)(s)  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #60 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)
class IntervalBin(Bin[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #63 (line in Coconut source)
    """
    class (Bin b, Ord (BinValue b)) => IntervalBin b where
        binInterval :: b -> Int -> (BinValue b, BinValue b)
        binsList    :: b -> Vector (BinValue b, BinValue b)
    -- bins that are intervals
    """  #69 (line in Coconut source)

    def __binInterval__(self, i: int) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_A_1]):  #71 (line in Coconut source)
        raise NotImplementedError("binInterval")  #72 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #72 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #72 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)
class Bin1D(IntervalBin[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #75 (line in Coconut source)
    """
    class IntervalBin b => Bin1D b where
        lowerLimit :: b -> BinValue b
        upperLimit :: b -> BinValue b
    -- bins that are one interval together
    """  #81 (line in Coconut source)

    def __lowerLimit__(self) -> _coconut_typevar_A_2:  #83 (line in Coconut source)
        return self.__binInterval__(0)[0]  #83 (line in Coconut source)


    def __upperLimit__(self) -> _coconut_typevar_A_2:  #85 (line in Coconut source)
        return self.__binInterval__(self.__nBins__() - 1)[1]  #85 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #85 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #85 (line in Coconut source)

class SliceableBin():  #88 (line in Coconut source)
    """
    class Bin b => SliceableBin b where
        unsafeSliceBin :: Int -> Int -> b -> b
    """  #92 (line in Coconut source)

    def __sliceBin__(self, i: int, j: int) -> T.Any:  #94 (line in Coconut source)
        raise NotImplementedError("unsafeSliceBin")  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #95 (line in Coconut source)

class MergeableBin():  #98 (line in Coconut source)
    """
    class Bin b => MergeableBin b where
        unsafeMergeBins :: CutDirection -> Int -> b -> b
    """  #102 (line in Coconut source)

    def __mergeBins__(self, cut: CutDirection, k: int) -> T.Any:  #104 (line in Coconut source)
        raise NotImplementedError("unsafeMergeBins")  #105 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #105 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #108 (line in Coconut source)
class VariableBin(_coconut.typing.Generic[_coconut_typevar_A_3]):  #108 (line in Coconut source)
    """
    class Bin b => VariableBin b where
        binSizeN :: b -> Int -> BinValue b
    """  #112 (line in Coconut source)

    def __binSizeN__(self, i: int) -> _coconut_typevar_A_3:  #114 (line in Coconut source)
        raise NotImplementedError("binSizeN")  #115 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #118 (line in Coconut source)
class UniformBin(VariableBin[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #118 (line in Coconut source)
    """
    class VariableBin b => UniformBin b where
        binSize :: b -> BinValue b
    """  #122 (line in Coconut source)

    @_coconut_tco  #124 (line in Coconut source)
    def __binSize__(self) -> _coconut_typevar_A_4:  #124 (line in Coconut source)
        return _coconut_tail_call_of(self.__binSizeN__)(0)  #124 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #124 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #124 (line in Coconut source)

class _coconut_union_CutDirection(_coconut.union_base):  #127 (line in Coconut source)
    """
    data CutDirection = CutLower | CutHigher
    -- where to drop the bins that are left over
    """  #131 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    if TYPE_CHECKING:  #127 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CutLower], _coconut.typing.Type[CutHigher]], ...]]'  #127 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CutDirection]]'  #127 (line in Coconut source)
    else:  #127 (line in Coconut source)
        _coconut_union_variants = ('CutLower', 'CutHigher')  #127 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CutDirection = _coconut.class_named(_coconut_py_str('CutDirection'))(_coconut_union_CutDirection)  #127 (line in Coconut source)
class CutLower(_coconut_union_CutDirection, _coconut.collections.namedtuple("CutLower", ()), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ()  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)

class CutHigher(_coconut_union_CutDirection, _coconut.collections.namedtuple("CutHigher", ()), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ()  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)



# Their functions:


if TYPE_CHECKING:  #127 (line in Coconut source)
    CutDirection: _coconut.typing.TypeAlias = CutLower | CutHigher  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    _coconut_union_CutDirection.__union_variants__ = (CutLower, CutHigher)  #127 (line in Coconut source)
    _coconut_union_CutDirection.__union__ = _coconut_union_CutDirection  #127 (line in Coconut source)
    CutDirection = _coconut_union_CutDirection  #127 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def toIndex(b: Bin[_coconut_typevar_A_5], x: _coconut_typevar_A_5) -> int:  #139 (line in Coconut source)
    """
    toIndex :: Bin b => b -> BinValue b -> Int
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__toIndex__"))(x)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toIndex)  #139 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def fromIndex(b: Bin[_coconut_typevar_A_6], i: int) -> _coconut_typevar_A_6:  #146 (line in Coconut source)
    """
    fromIndex :: Bin b => b -> Int -> BinValue b
    -- the middle of a bin
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__fromIndex__"))(i)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIndex)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def nBins(b: Bin[T.Any]) -> int:  #154 (line in Coconut source)
    """
    nBins :: Bin b => b -> Int
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__nBins__"))()  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nBins)  #154 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def inRange(b: Bin[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> bool:  #161 (line in Coconut source)
    """
    inRange :: Bin b => b -> BinValue b -> Bool
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__inRange__"))(x)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRange)  #161 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #168 (line in Coconut source)

def binsCenters(b: Bin[_coconut_typevar_A_8]) -> T.Tuple[_coconut_typevar_A_8, ...]:  #168 (line in Coconut source)
    """
    binsCenters :: (Bin b, Vector v (BinValue b)) => b -> v (BinValue b)
    """  #171 (line in Coconut source)
    return tuple((fromIndex(b, i) for i in range(nBins(b))))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binsCenters)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def binEq(b: Bin[T.Any], c: Bin[T.Any]) -> bool:  #175 (line in Coconut source)
    """
    binEq :: BinEq b => b -> b -> Bool
    -- whether bins are the same, or as good as, if they hold floats
    """  #179 (line in Coconut source)
    if not (type(b) is type(c)):  #180 (line in Coconut source)
        return False  #180 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__binEq__"))(c)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binEq)  #175 (line in Coconut source)


def _close(x: T.Any, y: T.Any, size: T.Any) -> bool:  #183 (line in Coconut source)
    """Whether the difference between two numbers is nothing, for numbers of that size."""  #184 (line in Coconut source)
    return x == y or abs(x - y) < 3e-11 * abs(size)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #183 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def binInterval(b: IntervalBin[_coconut_typevar_A_9], i: int) -> (_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_A_9]):  #188 (line in Coconut source)
    """
    binInterval :: IntervalBin b => b -> Int -> (BinValue b, BinValue b)
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__binInterval__"))(i)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binInterval)  #188 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #195 (line in Coconut source)

def binsList(b: IntervalBin[_coconut_typevar_A_10]) -> T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_A_10]), ...]:  #195 (line in Coconut source)
    """
    binsList :: (IntervalBin b, Vector v (BinValue b, BinValue b)) => b -> v (BinValue b, BinValue b)
    """  #198 (line in Coconut source)
    return tuple((binInterval(b, i) for i in range(nBins(b))))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binsList)  #195 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def lowerLimit(b: Bin1D[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #202 (line in Coconut source)
    """
    lowerLimit :: Bin1D b => b -> BinValue b
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__lowerLimit__"))()  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerLimit)  #202 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def upperLimit(b: Bin1D[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #209 (line in Coconut source)
    """
    upperLimit :: Bin1D b => b -> BinValue b
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__upperLimit__"))()  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperLimit)  #209 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", bound='SliceableBin', infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def unsafeSliceBin(i: int, j: int, b: _coconut_typevar_B_0) -> _coconut_typevar_B_0:  #216 (line in Coconut source)
    """
    unsafeSliceBin :: SliceableBin b => Int -> Int -> b -> b
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__sliceBin__"))(i, j)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSliceBin)  #216 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", bound='SliceableBin', infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def sliceBin(i: int, j: int, b: _coconut_typevar_B_1) -> _coconut_typevar_B_1:  #223 (line in Coconut source)
    """
    sliceBin :: SliceableBin b => Int -> Int -> b -> b
    -- the bins from the first index to the second one, with both
    """  #227 (line in Coconut source)
    if 0 <= i <= j < nBins(T.cast(T.Any, b)):  #230 (line in Coconut source)
        return _coconut_tail_call_of(unsafeSliceBin)(i, j, b)  #229 (line in Coconut source)
    return _coconut_tail_call_of(error)("sliceBin: bad slice")  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sliceBin)  #223 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", bound='MergeableBin', infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def unsafeMergeBins(cut: CutDirection, k: int, b: _coconut_typevar_B_2) -> _coconut_typevar_B_2:  #235 (line in Coconut source)
    """
    unsafeMergeBins :: MergeableBin b => CutDirection -> Int -> b -> b
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__mergeBins__"))(cut, k)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeMergeBins)  #235 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", bound='MergeableBin', infer_variance=True)  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def mergeBins(cut: CutDirection, k: int, b: _coconut_typevar_B_3) -> _coconut_typevar_B_3:  #242 (line in Coconut source)
        """
    mergeBins :: MergeableBin b => CutDirection -> Int -> b -> b
    -- makes one bin of every k, and drops what's left over on one side. If
    --  there are fewer than k, they're all one bin.
    """  #242 (line in Coconut source)

        if nBins(T.cast(T.Any, b)) == 0:  #249 (line in Coconut source)
            return b  #249 (line in Coconut source)
        if k <= 0:  #250 (line in Coconut source)
            return error("mergeBins: non-positive number of bins")  #250 (line in Coconut source)
        _coconut_case_b_0 = _coconut_sentinel  #251 (line in Coconut source)
        return unsafeMergeBins(cut, min(k, nBins(T.cast(T.Any, _coconut_case_b_0))), _coconut_case_b_0)  #251 (line in Coconut source)


else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('0 cut, k, b', {"cut": 'CutDirection', "k": 'int'})  #242 (line in Coconut source)
    def mergeBins(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)
        """
    mergeBins :: MergeableBin b => CutDirection -> Int -> b -> b
    -- makes one bin of every k, and drops what's left over on one side. If
    --  there are fewer than k, they're all one bin.
    """  #242 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #242 (line in Coconut source)
        if not _coconut_match_check_0:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #249 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_0  #249 (line in Coconut source)
                if not _coconut_match_kwargs:  #249 (line in Coconut source)
                    _coconut_match_check_0 = True  #249 (line in Coconut source)
            if _coconut_match_check_0:  #249 (line in Coconut source)
                b = _coconut_match_set_name_b  #249 (line in Coconut source)
                if nBins(T.cast(T.Any, b)) == 0:  #249 (line in Coconut source)

                    return b  #249 (line in Coconut source)
                else:  #249 (line in Coconut source)
                    _coconut_match_check_0 = False  #249 (line in Coconut source)

        if not _coconut_match_check_0:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs):  #250 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[1]  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_0 = True  #250 (line in Coconut source)
            if _coconut_match_check_0:  #250 (line in Coconut source)
                k = _coconut_match_set_name_k  #250 (line in Coconut source)
                if k <= 0:  #250 (line in Coconut source)

                    return _coconut_tail_call_of(error)("mergeBins: non-positive number of bins")  #250 (line in Coconut source)
                else:  #250 (line in Coconut source)
                    _coconut_match_check_0 = False  #250 (line in Coconut source)

        if not _coconut_match_check_0:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cut" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cut")  #251 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #251 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #251 (line in Coconut source)
                _coconut_match_set_name_cut = _coconut_match_temp_1  #251 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_2  #251 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_3  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_0 = True  #251 (line in Coconut source)
            if _coconut_match_check_0:  #251 (line in Coconut source)
                cut = _coconut_match_set_name_cut  #251 (line in Coconut source)
                k = _coconut_match_set_name_k  #251 (line in Coconut source)
                b = _coconut_match_set_name_b  #251 (line in Coconut source)

                return _coconut_tail_call_of(unsafeMergeBins)(cut, min(k, nBins(T.cast(T.Any, b))), b)  #251 (line in Coconut source)



        if _coconut_match_check_0 is False:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mergeBins[B <: MergeableBin]', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)




def _merged(cut: CutDirection, k: int, n: int) -> (_coconut.typing.Tuple[int, int]):  #254 (line in Coconut source)
    """How many of n bins are dropped before the first of k together, and how many those are then."""  #255 (line in Coconut source)
    return (n % k if (_coconut.isinstance)(cut, CutLower) else 0, n // k)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #254 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def binSizeN(b: VariableBin[_coconut_typevar_A_13], i: int) -> _coconut_typevar_A_13:  #259 (line in Coconut source)
    """
    binSizeN :: VariableBin b => b -> Int -> BinValue b
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__binSizeN__"))(i)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binSizeN)  #259 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def binSize(b: UniformBin[_coconut_typevar_A_14]) -> _coconut_typevar_A_14:  #266 (line in Coconut source)
    """
    binSize :: UniformBin b => b -> BinValue b
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(method(b, "__binSize__"))()  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binSize)  #266 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def convertBin(tp: T.Any, b: Bin[T.Any]) -> T.Any:  #273 (line in Coconut source)
    """
    convertBin :: ConvertBin b b' => b -> b'
    -- convertBin(BinD, binI(0, 5)) gives the same bins as another type, as
    --  many of them (or an error, if there's no way to)
    """  #278 (line in Coconut source)
    _coconut_where_cls_0, _coconut_where_args_0 = type_parts(tp)  #284 (line in Coconut source)


    if (defines)(_coconut_where_cls_0, "__convertBin__"):  #281 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_cls_0, "__convertBin__"))(b, *_coconut_where_args_0)  #280 (line in Coconut source)
    return _coconut_tail_call_of(_no_conversion)(_coconut_where_cls_0, b)  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertBin)  #273 (line in Coconut source)


def _no_conversion(cls: T.Any, b: T.Any) -> T.Any:  #287 (line in Coconut source)
    raise TypeError(f"can't convert a {type(b).__name__} to a {cls.__name__}")  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_conversion)  #287 (line in Coconut source)


__all__ = [  #291 (line in Coconut source)
    "Bin",  #292 (line in Coconut source)
    "toIndex",  #293 (line in Coconut source)
    "fromIndex",  #294 (line in Coconut source)
    "nBins",  #295 (line in Coconut source)
    "inRange",  #296 (line in Coconut source)
    "binsCenters",  #297 (line in Coconut source)
    "binEq",  #298 (line in Coconut source)
    "IntervalBin",  #299 (line in Coconut source)
    "binInterval",  #300 (line in Coconut source)
    "binsList",  #301 (line in Coconut source)
    "Bin1D",  #302 (line in Coconut source)
    "lowerLimit",  #303 (line in Coconut source)
    "upperLimit",  #304 (line in Coconut source)
    "SliceableBin",  #305 (line in Coconut source)
    "unsafeSliceBin",  #306 (line in Coconut source)
    "sliceBin",  #307 (line in Coconut source)
    "MergeableBin",  #308 (line in Coconut source)
    "unsafeMergeBins",  #309 (line in Coconut source)
    "CutDirection",  #310 (line in Coconut source)
    "CutLower",  #311 (line in Coconut source)
    "CutHigher",  #312 (line in Coconut source)
    "mergeBins",  #313 (line in Coconut source)
    "VariableBin",  #314 (line in Coconut source)
    "binSizeN",  #315 (line in Coconut source)
    "UniformBin",  #316 (line in Coconut source)
    "binSize",  #317 (line in Coconut source)
    "convertBin"]  #318 (line in Coconut source)
