#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x88a5b482

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/Histogram/Bin/LogBinD.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Histogram.Bin.LogBinD: bins each of which is so many times as large as the
one before.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import math as _math  #6 (line in Coconut source)

from prelude.base.classes import liftA3  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _close  #11 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _floored  #11 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _merged  #11 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import Bin1D  #11 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import CutDirection  #11 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import MergeableBin  #11 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import SliceableBin  #11 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import VariableBin  #11 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import keyword  #21 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import value  #21 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import ReadPrec  #22 (line in Coconut source)


class LogBinD(_coconut.NamedTuple("LogBinD", [("base", 'float'), ("ratio", 'float'), ("size", 'int')]),  #25 (line in Coconut source)
    Bin1D[float], VariableBin[float], SliceableBin, MergeableBin):  #29 (line in Coconut source)
    """
    data LogBinD  -- the lower bound, the ratio of bins' sizes, and how many there are
    """  #32 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('base', 'ratio', 'size')  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        base: float  #25 (line in Coconut source)
        ratio: float  #25 (line in Coconut source)
        size: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (base, ratio, size,) = _coconut.data_field_getters(3)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __toIndex__(self, x: float) -> int:  #34 (line in Coconut source)
        _coconut_where_times_0 = x / self.base  #39 (line in Coconut source)

        if _coconut_where_times_0 > 0 and self.size:  #36 (line in Coconut source)
            return _coconut_tail_call_of(_floored)(_math.log(_coconut_where_times_0) / _math.log(self.ratio))  #35 (line in Coconut source)
        return -1  #36 (line in Coconut source)


    def __fromIndex__(self, i: int) -> float:  #41 (line in Coconut source)
        return self.base * self.ratio**(i + 0.5)  #41 (line in Coconut source)


    def __nBins__(self) -> int:  #43 (line in Coconut source)
        return self.size  #43 (line in Coconut source)


    def __binInterval__(self, i: int) -> (_coconut.typing.Tuple[float, float]):  #45 (line in Coconut source)
        _coconut_where_lo_0 = self.base * self.ratio**i  #46 (line in Coconut source)

        return (_coconut_where_lo_0, _coconut_where_lo_0 * self.ratio)  #45 (line in Coconut source)


    def __lowerLimit__(self) -> float:  #48 (line in Coconut source)
        return self.base  #48 (line in Coconut source)


    def __upperLimit__(self) -> float:  #50 (line in Coconut source)
        return self.base * self.ratio**self.size  #50 (line in Coconut source)


    def __sliceBin__(self, i: int, j: int) -> LogBinD:  #52 (line in Coconut source)
        return LogBinD(self.base * self.ratio**i, self.ratio, j - i + 1)  #53 (line in Coconut source)


    def __mergeBins__(self, cut: CutDirection, k: int) -> LogBinD:  #55 (line in Coconut source)
        _coconut_where_off_0, _coconut_where_n_0 = _merged(cut, k, self.size)  #57 (line in Coconut source)

        return LogBinD(self.base * self.ratio**_coconut_where_off_0, self.ratio**k, _coconut_where_n_0)  #56 (line in Coconut source)


    def __binSizeN__(self, i: int) -> float:  #59 (line in Coconut source)
        _coconut_where_lo_1, _coconut_where_hi_0 = self.__binInterval__(i)  #60 (line in Coconut source)

        return _coconut_where_hi_0 - _coconut_where_lo_1  #59 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __binEq__(self, other: LogBinD) -> bool:  #62 (line in Coconut source)
        if TYPE_CHECKING:  #62 (line in Coconut source)
            return (self.size == other.size  #63 (line in Coconut source)
                and _close(self.base, other.base, self.base)  #64 (line in Coconut source)
                and _close(self.ratio, other.ratio, self.ratio))  #65 (line in Coconut source)
        else:  #63 (line in Coconut source)
            _coconut_tail_operand_0 = self.size == other.size  #63 (line in Coconut source)
            if not _coconut_tail_operand_0:  #64 (line in Coconut source)
                return _coconut_tail_operand_0  #64 (line in Coconut source)
            _coconut_tail_operand_0 = _close(self.base, other.base, self.base)  #64 (line in Coconut source)
            if not _coconut_tail_operand_0:  #65 (line in Coconut source)
                return _coconut_tail_operand_0  #65 (line in Coconut source)
            return _coconut_tail_call_of(_close)(self.ratio, other.ratio, self.ratio)  #65 (line in Coconut source)



    def __show__(self) -> str:  #68 (line in Coconut source)
        return f"# LogBinD\n# Lo   = {show(self.base)}\n# N    = {show(self.size)}\n# Hi   = {show(self.__upperLimit__())}\n"  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def __readBin__() -> ReadPrec[LogBinD]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(keyword("LogBinD").__bind__)(  #72 (line in Coconut source)
            lambda _: liftA3(logBinD, value("Lo", float), value("N", int), value("Hi", float)))  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('base', 'ratio', 'size'))  #72 (line in Coconut source)

def logBinDIncrement(b: LogBinD) -> float:  #77 (line in Coconut source)
    """
    logBinDIncrement :: LogBinD -> Double
    """  #80 (line in Coconut source)
    return b.ratio  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logBinDIncrement)  #77 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def logBinD(lo: float, n: int, hi: float) -> LogBinD:  #84 (line in Coconut source)
        """
    logBinD :: Double -> Int -> Double -> LogBinD
    -- from a lower bound, how many bins there are, and an upper bound
    """  #84 (line in Coconut source)

        if lo * hi <= 0:  #90 (line in Coconut source)
            return error("logBinD: interval must not include zero")  #90 (line in Coconut source)
        if n < 0:  #91 (line in Coconut source)
            return error("logBinD: negative number of bins")  #91 (line in Coconut source)
        return LogBinD(float(lo), (hi / lo)**(1 / max(n, 1)), n)  #92 (line in Coconut source)


else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('0 lo, n, hi', {"lo": 'float', "n": 'int', "hi": 'float', "return": 'LogBinD'})  #84 (line in Coconut source)
    def logBinD(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        """
    logBinD :: Double -> Int -> Double -> LogBinD
    -- from a lower bound, how many bins there are, and an upper bound
    """  #84 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("lo" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("hi" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hi")  #90 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_match_temp_0  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #90 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #90 (line in Coconut source)
                if lo * hi <= 0:  #90 (line in Coconut source)

                    return _coconut_tail_call_of(error)("logBinD: interval must not include zero")  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut_match_check_0 = False  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                n = _coconut_match_set_name_n  #91 (line in Coconut source)
                if n < 0:  #91 (line in Coconut source)

                    return _coconut_tail_call_of(error)("logBinD: negative number of bins")  #91 (line in Coconut source)
                else:  #91 (line in Coconut source)
                    _coconut_match_check_0 = False  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("lo" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hi" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lo")  #92 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #92 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hi")  #92 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_match_temp_1  #92 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_2  #92 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_match_temp_3  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #92 (line in Coconut source)
                n = _coconut_match_set_name_n  #92 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #92 (line in Coconut source)

                return LogBinD(float(lo), (hi / lo)**(1 / max(n, 1)), n)  #92 (line in Coconut source)



        if _coconut_match_check_0 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def logBinD', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




if TYPE_CHECKING:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def logBinDN(lo: float, ratio: float, n: int) -> LogBinD:  #95 (line in Coconut source)
        """
    logBinDN :: Double -> Double -> Int -> LogBinD
    -- from a lower bound, a ratio that's greater than 1, and how many bins there are
    """  #95 (line in Coconut source)

        if lo == 0:  #101 (line in Coconut source)
            return error("logBinDN: zero lower bound")  #101 (line in Coconut source)
        if ratio <= 1:  #102 (line in Coconut source)
            return error("logBinDN: increment isn't greater than 1")  #102 (line in Coconut source)
        if n < 0:  #103 (line in Coconut source)
            return error("logBinDN: negative number of bins")  #103 (line in Coconut source)
        return LogBinD(float(lo), float(ratio), n)  #104 (line in Coconut source)


else:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    @_coconut_match_params('0 lo, ratio, n', {"lo": 'float', "ratio": 'float', "n": 'int', "return": 'LogBinD'})  #95 (line in Coconut source)
    def logBinDN(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
        """
    logBinDN :: Double -> Double -> Int -> LogBinD
    -- from a lower bound, a ratio that's greater than 1, and how many bins there are
    """  #95 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #95 (line in Coconut source)
        if not _coconut_match_check_1:  #101 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("lo" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_match_args[0]  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #101 (line in Coconut source)
                if lo == 0:  #101 (line in Coconut source)

                    return _coconut_tail_call_of(error)("logBinDN: zero lower bound")  #101 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    _coconut_match_check_1 = False  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ratio" not in _coconut_match_kwargs):  #102 (line in Coconut source)
                _coconut_match_set_name_ratio = _coconut_match_args[1]  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                ratio = _coconut_match_set_name_ratio  #102 (line in Coconut source)
                if ratio <= 1:  #102 (line in Coconut source)

                    return _coconut_tail_call_of(error)("logBinDN: increment isn't greater than 1")  #102 (line in Coconut source)
                else:  #102 (line in Coconut source)
                    _coconut_match_check_1 = False  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #103 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_4  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                n = _coconut_match_set_name_n  #103 (line in Coconut source)
                if n < 0:  #103 (line in Coconut source)

                    return _coconut_tail_call_of(error)("logBinDN: negative number of bins")  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_1 = False  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("lo" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ratio" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lo")  #104 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ratio")  #104 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #104 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_match_temp_5  #104 (line in Coconut source)
                _coconut_match_set_name_ratio = _coconut_match_temp_6  #104 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_7  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #104 (line in Coconut source)
                ratio = _coconut_match_set_name_ratio  #104 (line in Coconut source)
                n = _coconut_match_set_name_n  #104 (line in Coconut source)

                return LogBinD(float(lo), float(ratio), n)  #104 (line in Coconut source)



        if _coconut_match_check_1 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def logBinDN', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




__all__ = ["LogBinD", "logBinDIncrement", "logBinD", "logBinDN"]  #107 (line in Coconut source)
