#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef21db8b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Histogram/Bin/BinF.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Histogram.Bin.BinF: bins of the same size. BinD's are of floats, and
BinF's of any type of numbers that can be divided, such as Fractions.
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

from prelude.base.classes import liftA3  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinI import BinI  #11 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinInt import BinInt  #12 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _close  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _floored  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _merged  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _no_conversion  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import Bin  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import Bin1D  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import CutDirection  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import MergeableBin  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import SliceableBin  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import UniformBin  #13 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import keyword  #25 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import value  #25 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import ReadPrec  #26 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #29 (line in Coconut source)
class _Even(Bin1D[_coconut_typevar_F_0], UniformBin[_coconut_typevar_F_0], SliceableBin, MergeableBin, _coconut.typing.Generic[_coconut_typevar_F_0]):  #29 (line in Coconut source)
    """What BinF and BinD have in common: they're a base, a step, and a size."""  #30 (line in Coconut source)

    @_coconut_tco  #32 (line in Coconut source)
    def __toIndex__(self: T.Any, x: _coconut_typevar_F_0) -> int:  #32 (line in Coconut source)
        return _coconut_tail_call_of(_floored)((x - self.base) / self.step)  #32 (line in Coconut source)


    def __fromIndex__(self: T.Any, i: int) -> _coconut_typevar_F_0:  #34 (line in Coconut source)
        return self.step / 2 + i * self.step + self.base  #35 (line in Coconut source)


    def __nBins__(self: T.Any) -> int:  #37 (line in Coconut source)
        return self.size  #37 (line in Coconut source)


    def __binInterval__(self: T.Any, i: int) -> (_coconut.typing.Tuple[_coconut_typevar_F_0, _coconut_typevar_F_0]):  #39 (line in Coconut source)
        _coconut_where_lo_0 = self.base + self.step * i  #40 (line in Coconut source)

        return (_coconut_where_lo_0, _coconut_where_lo_0 + self.step)  #39 (line in Coconut source)


    def __lowerLimit__(self: T.Any) -> _coconut_typevar_F_0:  #42 (line in Coconut source)
        return self.base  #42 (line in Coconut source)


    def __upperLimit__(self: T.Any) -> _coconut_typevar_F_0:  #44 (line in Coconut source)
        return self.base + self.step * self.size  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __sliceBin__(self: T.Any, i: int, j: int) -> T.Any:  #46 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(base=self.base + self.step * i, size=j - i + 1)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __mergeBins__(self: T.Any, cut: CutDirection, k: int) -> T.Any:  #49 (line in Coconut source)
        _coconut_where_off_0, _coconut_where_n_0 = _merged(cut, k, self.size)  #51 (line in Coconut source)

        return _coconut_tail_call_of(type(self))(self.base + self.step * _coconut_where_off_0, self.step * k, _coconut_where_n_0)  #50 (line in Coconut source)


    def __binSizeN__(self: T.Any, i: int) -> _coconut_typevar_F_0:  #53 (line in Coconut source)
        return self.step  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __binEq__(self: T.Any, other: T.Any) -> bool:  #55 (line in Coconut source)
        if TYPE_CHECKING:  #55 (line in Coconut source)
            return (self.size == other.size  #56 (line in Coconut source)
                and _close(self.step, other.step, self.step)  #57 (line in Coconut source)
                and _close(self.base, other.base, self.step * self.size))  #58 (line in Coconut source)
        else:  #56 (line in Coconut source)
            _coconut_tail_operand_0 = self.size == other.size  #56 (line in Coconut source)
            if not _coconut_tail_operand_0:  #57 (line in Coconut source)
                return _coconut_tail_operand_0  #57 (line in Coconut source)
            _coconut_tail_operand_0 = _close(self.step, other.step, self.step)  #57 (line in Coconut source)
            if not _coconut_tail_operand_0:  #58 (line in Coconut source)
                return _coconut_tail_operand_0  #58 (line in Coconut source)
            return _coconut_tail_call_of(_close)(self.base, other.base, self.step * self.size)  #58 (line in Coconut source)



    def __show__(self: T.Any) -> str:  #61 (line in Coconut source)
        return f"# {type(self).__name__}\n# Base = {show(self.base)}\n# Step = {show(self.step)}\n# N    = {show(self.size)}\n"  #62 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #62 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #62 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def _read(make: _coconut.typing.Callable[[T.Any, T.Any, int], T.Any], tp: T.Any) -> ReadPrec[T.Any]:  #65 (line in Coconut source)
    return _coconut_tail_call_of(keyword(make.__name__).__bind__)(  #66 (line in Coconut source)
        lambda _: liftA3(make, value("Base", tp), value("Step", tp), value("N", int)))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #65 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _from_ints(make: T.Any, number: T.Any, b: Bin[T.Any]) -> T.Any:  #71 (line in Coconut source)
    _coconut_where_half_0 = number(1) / 2  #77 (line in Coconut source)


    if (isinstance)(b, make):  #73 (line in Coconut source)
        return b  #73 (line in Coconut source)
    if (isinstance)(b, BinI):  #73 (line in Coconut source)
        return _coconut_tail_call_of(make)(number(b.lo) - _coconut_where_half_0, number(1), b.hi - b.lo + 1)  #73 (line in Coconut source)
    if (isinstance)(b, BinInt):  #74 (line in Coconut source)
        return _coconut_tail_call_of(make)(number(b.base) - _coconut_where_half_0, number(b.step), b.size)  #74 (line in Coconut source)
    return _coconut_tail_call_of(_no_conversion)(make, b)  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_ints)  #71 (line in Coconut source)


_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_BinF(_coconut.typing.Tuple['_coconut_typevar_F_1', '_coconut_typevar_F_1', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_1]):  #80 (line in Coconut source)
        __match_args__ = ('base', 'step', 'size')  #80 (line in Coconut source)
        def __new__(cls, base: '_coconut_typevar_F_1', step: '_coconut_typevar_F_1', size: 'int'):  #80 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def base(self) -> '_coconut_typevar_F_1':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def step(self) -> '_coconut_typevar_F_1':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def size(self) -> 'int':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_BinF(_coconut.NamedTuple("BinF", [("base", '_coconut_typevar_F_1'), ("step", '_coconut_typevar_F_1'), ("size", 'int')]), _coconut.typing.Generic[_coconut_typevar_F_1]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
class BinF(_coconut_data_fields_BinF[_coconut_typevar_F_1], _Even[_coconut_typevar_F_1], _coconut.typing.Generic[_coconut_typevar_F_1]):  #80 (line in Coconut source)
    """
    data BinF f = BinF f f Int
    -- the lower bound, the size of each bin, and how many there are. A bin
    --  has its lower end, but not its upper one.
    """  #85 (line in Coconut source)

    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('base', 'step', 'size')  #80 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        base: _coconut_typevar_F_1  #80 (line in Coconut source)
        step: _coconut_typevar_F_1  #80 (line in Coconut source)
        size: int  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (base, step, size,) = _coconut.data_field_getters(3)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #80 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #80 (line in Coconut source)
        __iter_getitem__ = None  #80 (line in Coconut source)

    @staticmethod  #87 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def __readBin__(tp: T.Any=float) -> ReadPrec[BinF[T.Any]]:  #88 (line in Coconut source)
        return _coconut_tail_call_of(_read)(BinF, tp)  #88 (line in Coconut source)


    @staticmethod  #90 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def __convertBin__(b: Bin[T.Any], tp: T.Any=float) -> BinF[T.Any]:  #91 (line in Coconut source)
        return _coconut_tail_call_of(_from_ints)(BinF, tp, b)  #92 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('base', 'step', 'size'))  #92 (line in Coconut source)

class BinD(_coconut.NamedTuple("BinD", [("base", 'float'), ("step", 'float'), ("size", 'int')]), _Even[float]):  #95 (line in Coconut source)
    """
    data BinD = BinD Double Double Int
    """  #98 (line in Coconut source)

    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('base', 'step', 'size')  #95 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        base: float  #95 (line in Coconut source)
        step: float  #95 (line in Coconut source)
        size: int  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (base, step, size,) = _coconut.data_field_getters(3)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #95 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #95 (line in Coconut source)
        __iter_getitem__ = None  #95 (line in Coconut source)

    @staticmethod  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def __readBin__() -> ReadPrec[BinD]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(_read)(BinD, float)  #101 (line in Coconut source)


    @staticmethod  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def __convertBin__(b: Bin[T.Any]) -> BinD:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_from_ints)(BinD, float, b)  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('base', 'step', 'size'))  #104 (line in Coconut source)

if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def _by_number(make: T.Any, lo: T.Any, n: int, hi: T.Any) -> T.Any:  #107 (line in Coconut source)
        """Bins from a range and how many there are."""  #107 (line in Coconut source)

        _coconut_case_make_0 = make  #110 (line in Coconut source)
        if n <= 0:  #110 (line in Coconut source)
            return error(f"b{_coconut_case_make_0.__name__[1:]}: nonpositive number of bins")  #111 (line in Coconut source)
        _coconut_case_make_1 = make  #112 (line in Coconut source)
        _coconut_case_lo_0 = lo  #112 (line in Coconut source)
        _coconut_case_hi_0 = hi  #112 (line in Coconut source)
        if _coconut_case_lo_0 == _coconut_case_hi_0:  #112 (line in Coconut source)
            return error(f"b{_coconut_case_make_1.__name__[1:]}: empty range")  #112 (line in Coconut source)
        return make(lo, (hi - lo) / n, n)  #113 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('0 make, lo, n, hi', {"make": 'T.Any', "lo": 'T.Any', "n": 'int', "hi": 'T.Any', "return": 'T.Any'})  #107 (line in Coconut source)
    def _by_number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """Bins from a range and how many there are."""  #107 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #107 (line in Coconut source)
        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("make" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[2]  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                make = _coconut_match_set_name_make  #110 (line in Coconut source)
                n = _coconut_match_set_name_n  #110 (line in Coconut source)
                if n <= 0:  #110 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"b{make.__name__[1:]}: nonpositive number of bins")  #111 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_0 = False  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("make" not in _coconut_match_kwargs) and ("lo" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("hi" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_match_args[1]  #112 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("hi")  #112 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_match_temp_0  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                make = _coconut_match_set_name_make  #112 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #112 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #112 (line in Coconut source)
                if lo == hi:  #112 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"b{make.__name__[1:]}: empty range")  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_0 = False  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("make" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("lo" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("hi" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("make")  #113 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("lo")  #113 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #113 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("hi")  #113 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_match_temp_1  #113 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_match_temp_2  #113 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #113 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_match_temp_4  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                make = _coconut_match_set_name_make  #113 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #113 (line in Coconut source)
                n = _coconut_match_set_name_n  #113 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #113 (line in Coconut source)

                return _coconut_tail_call_of(make)(lo, (hi - lo) / n, n)  #113 (line in Coconut source)



        if _coconut_match_check_0 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _by_number', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




if TYPE_CHECKING:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def _by_step(make: T.Any, lo: T.Any, step: T.Any, n: int, name: str) -> T.Any:  #116 (line in Coconut source)
        """Bins from where they start, their size, and how many there are."""  #116 (line in Coconut source)

        if n <= 0:  #119 (line in Coconut source)
            return error(f"{name}: nonpositive number of bins")  #119 (line in Coconut source)
        _coconut_case_step_0 = step  #120 (line in Coconut source)
        if _coconut_case_step_0 == 0:  #120 (line in Coconut source)
            return error(f"{name}: bins without a size")  #120 (line in Coconut source)
        _coconut_case_make_2 = make  #121 (line in Coconut source)
        _coconut_case_lo_1 = lo  #121 (line in Coconut source)
        _coconut_case_step_1 = step  #121 (line in Coconut source)
        if _coconut_case_step_1 < 0:  #121 (line in Coconut source)
            return _coconut_case_make_2(_coconut_case_lo_1 + _coconut_case_step_1 * n, -_coconut_case_step_1, n)  #121 (line in Coconut source)
        return make(lo, step, n)  #122 (line in Coconut source)


else:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_match_params('0 make, lo, step, n, name', {"make": 'T.Any', "lo": 'T.Any', "step": 'T.Any', "n": 'int', "name": 'str', "return": 'T.Any'})  #116 (line in Coconut source)
    def _by_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """Bins from where they start, their size, and how many there are."""  #116 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #116 (line in Coconut source)
        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("name" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("n")  #119 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("name")  #119 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_5  #119 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_6  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                n = _coconut_match_set_name_n  #119 (line in Coconut source)
                name = _coconut_match_set_name_name  #119 (line in Coconut source)
                if n <= 0:  #119 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"{name}: nonpositive number of bins")  #119 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_1 = False  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("step" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("name" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[2]  #120 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("name")  #120 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_7  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                step = _coconut_match_set_name_step  #120 (line in Coconut source)
                name = _coconut_match_set_name_name  #120 (line in Coconut source)
                if step == 0:  #120 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"{name}: bins without a size")  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut_match_check_1 = False  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("make" not in _coconut_match_kwargs) and ("lo" not in _coconut_match_kwargs) and ("step" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_match_args[1]  #121 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[2]  #121 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[3]  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                make = _coconut_match_set_name_make  #121 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #121 (line in Coconut source)
                step = _coconut_match_set_name_step  #121 (line in Coconut source)
                n = _coconut_match_set_name_n  #121 (line in Coconut source)
                if step < 0:  #121 (line in Coconut source)

                    return _coconut_tail_call_of(make)(lo + step * n, -step, n)  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_1 = False  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("make" not in _coconut_match_kwargs) and ("lo" not in _coconut_match_kwargs) and ("step" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_match_args[1]  #122 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[2]  #122 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[3]  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                make = _coconut_match_set_name_make  #122 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #122 (line in Coconut source)
                step = _coconut_match_set_name_step  #122 (line in Coconut source)
                n = _coconut_match_set_name_n  #122 (line in Coconut source)

                return _coconut_tail_call_of(make)(lo, step, n)  #122 (line in Coconut source)



        if _coconut_match_check_1 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _by_step', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




@_coconut_tco  #125 (line in Coconut source)
def _scaled(a: T.Any, b: T.Any, bins: T.Any, name: str) -> T.Any:  #125 (line in Coconut source)
    if b > 0:  #126 (line in Coconut source)
        return _coconut_tail_call_of(type(bins))(a + b * bins.base, b * bins.step, bins.size)  #126 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"{name}: b must be positive (b = {show(b)})")  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scaled)  #125 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def binF(lo: _coconut_typevar_F_2, n: int, hi: _coconut_typevar_F_2) -> BinF[_coconut_typevar_F_2]:  #131 (line in Coconut source)
    """
    binF :: RealFrac f => f -> Int -> f -> BinF f
    -- from a lower bound, how many bins there are, and an upper bound
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(_by_number)(BinF, lo, n, hi)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binF)  #131 (line in Coconut source)


_coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def binFn(lo: _coconut_typevar_F_3, step: _coconut_typevar_F_3, hi: _coconut_typevar_F_3) -> BinF[_coconut_typevar_F_3]:  #139 (line in Coconut source)
    """
    binFn :: RealFrac f => f -> f -> f -> BinF f
    -- from a lower bound, the size of bins, and about where they end
    """  #143 (line in Coconut source)
    _coconut_where_n_1: int = round((T.cast(T.Any, hi) - lo) / step)  #145 (line in Coconut source)


    if _coconut_where_n_1 > 0:  #144 (line in Coconut source)
        return BinF(lo, step, _coconut_where_n_1)  #144 (line in Coconut source)
    return _coconut_tail_call_of(error)("binFn: nonpositive number of bins")  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(binFn)  #139 (line in Coconut source)


_coconut_typevar_F_4 = _coconut.typing.TypeVar("_coconut_typevar_F_4", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def binFstep(lo: _coconut_typevar_F_4, step: _coconut_typevar_F_4, n: int) -> BinF[_coconut_typevar_F_4]:  #148 (line in Coconut source)
    """
    binFstep :: RealFrac f => f -> f -> Int -> BinF f
    -- from where bins begin, their size, and how many there are
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_by_step)(BinF, lo, step, n, "binFstep")  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binFstep)  #148 (line in Coconut source)


_coconut_typevar_F_5 = _coconut.typing.TypeVar("_coconut_typevar_F_5", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def scaleBinF(a: _coconut_typevar_F_5, b: _coconut_typevar_F_5, bins: BinF[_coconut_typevar_F_5]) -> BinF[_coconut_typevar_F_5]:  #156 (line in Coconut source)
    """
    scaleBinF :: (Show f, RealFrac f) => f -> f -> BinF f -> BinF f
    -- the bins that each x is in as a + b * x
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_scaled)(a, b, bins, "scaleBinF")  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleBinF)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def binD(lo: float, n: int, hi: float) -> BinD:  #164 (line in Coconut source)
    """
    binD :: Double -> Int -> Double -> BinD
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_by_number)(BinD, float(lo), n, float(hi))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binD)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def binDn(lo: float, step: float, hi: float) -> BinD:  #171 (line in Coconut source)
    """
    binDn :: Double -> Double -> Double -> BinD
    """  #174 (line in Coconut source)
    _coconut_where_n_2 = round((hi - lo) / step)  #179 (line in Coconut source)


    if _coconut_where_n_2 > 0:  #176 (line in Coconut source)
        return BinD(float(lo), float(step), _coconut_where_n_2)  #176 (line in Coconut source)
    return _coconut_tail_call_of(error)("binDn: nonpositive number of bins")  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(binDn)  #171 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def binDstep(lo: float, step: float, n: int) -> BinD:  #182 (line in Coconut source)
    """
    binDstep :: Double -> Double -> Int -> BinD
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(_by_step)(BinD, float(lo), float(step), n, "binDstep")  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binDstep)  #182 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def scaleBinD(a: float, b: float, bins: BinD) -> BinD:  #189 (line in Coconut source)
    """
    scaleBinD :: Double -> Double -> BinD -> BinD
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(_scaled)(float(a), float(b), bins, "scaleBinD")  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleBinD)  #189 (line in Coconut source)


__all__ = [  #196 (line in Coconut source)
    "BinF",  #197 (line in Coconut source)
    "binF",  #198 (line in Coconut source)
    "binFn",  #199 (line in Coconut source)
    "binFstep",  #200 (line in Coconut source)
    "scaleBinF",  #201 (line in Coconut source)
    "BinD",  #202 (line in Coconut source)
    "binD",  #203 (line in Coconut source)
    "binDn",  #204 (line in Coconut source)
    "binDstep",  #205 (line in Coconut source)
    "scaleBinD"]  #206 (line in Coconut source)
