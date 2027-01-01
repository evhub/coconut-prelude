#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x163bf565

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Data/Histogram/Bin/BinInt.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Histogram.Bin.BinInt: bins of as many ints each.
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



from prelude.base.classes import liftA3  #5 (line in Coconut source)
from prelude.base.show import show  #6 (line in Coconut source)
from prelude.base.types import error  #7 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinI import BinI  #8 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _merged  #9 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import _no_conversion  #9 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import Bin  #9 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import Bin1D  #9 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import CutDirection  #9 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import MergeableBin  #9 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import SliceableBin  #9 (line in Coconut source)
from prelude.Data.Histogram.Bin.Classes import UniformBin  #9 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import keyword  #19 (line in Coconut source)
from prelude.Data.Histogram.Bin.Read import value  #19 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadPrec import ReadPrec  #20 (line in Coconut source)


class BinInt(_coconut.NamedTuple("BinInt", [("base", 'int'), ("step", 'int'), ("size", 'int')]),  #23 (line in Coconut source)
    Bin1D[int], UniformBin[int], SliceableBin, MergeableBin):  #27 (line in Coconut source)
    """
    data BinInt = BinInt Int Int Int
    -- the least int that's in a bin, how many are in each, and how many
    --  bins there are
    """  #32 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('base', 'step', 'size')  #23 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        base: int  #23 (line in Coconut source)
        step: int  #23 (line in Coconut source)
        size: int  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (base, step, size,) = _coconut.data_field_getters(3)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #23 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #23 (line in Coconut source)
        __iter_getitem__ = None  #23 (line in Coconut source)

    def __toIndex__(self, x: int) -> int:  #34 (line in Coconut source)
        return (x - self.base) // self.step  #34 (line in Coconut source)

    # (the first int in the bin, as in Haskell)

    def __fromIndex__(self, i: int) -> int:  #37 (line in Coconut source)
        return i * self.step + self.base  #37 (line in Coconut source)


    def __nBins__(self) -> int:  #39 (line in Coconut source)
        return self.size  #39 (line in Coconut source)


    def __binInterval__(self, i: int) -> (_coconut.typing.Tuple[int, int]):  #41 (line in Coconut source)
        _coconut_where_lo_0 = self.base + i * self.step  #42 (line in Coconut source)

        return (_coconut_where_lo_0, _coconut_where_lo_0 + self.step - 1)  #41 (line in Coconut source)


    def __lowerLimit__(self) -> int:  #44 (line in Coconut source)
        return self.base  #44 (line in Coconut source)


    def __upperLimit__(self) -> int:  #46 (line in Coconut source)
        return self.base + self.step * self.size - 1  #46 (line in Coconut source)


    def __sliceBin__(self, i: int, j: int) -> BinInt:  #48 (line in Coconut source)
        return BinInt(self.base + i * self.step, self.step, j - i + 1)  #49 (line in Coconut source)


    def __mergeBins__(self, cut: CutDirection, k: int) -> BinInt:  #51 (line in Coconut source)
        _coconut_where_off_0, _coconut_where_n_0 = _merged(cut, k, self.size)  #53 (line in Coconut source)

        return BinInt(self.base + _coconut_where_off_0 * self.step, self.step * k, _coconut_where_n_0)  #52 (line in Coconut source)


    def __binSizeN__(self, i: int) -> int:  #55 (line in Coconut source)
        return self.step  #55 (line in Coconut source)


    def __show__(self) -> str:  #57 (line in Coconut source)
        return f"# BinInt\n# Base = {show(self.base)}\n# Step = {show(self.step)}\n# Bins = {show(self.size)}\n"  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def __readBin__() -> ReadPrec[BinInt]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(keyword("BinInt").__bind__)(  #61 (line in Coconut source)
            lambda _: liftA3(BinInt, value("Base", int), value("Step", int), value("Bins", int)))  #62 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __convertBin__(b: Bin[int]) -> BinInt:  #66 (line in Coconut source)
        if (_coconut.isinstance)(b, BinInt):  #68 (line in Coconut source)
            return b  #68 (line in Coconut source)
        if (isinstance)(b, BinI):  #68 (line in Coconut source)
            return BinInt(b.lo, 1, b.hi - b.lo + 1)  #68 (line in Coconut source)
        return _coconut_tail_call_of(_no_conversion)(BinInt, b)  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('base', 'step', 'size'))  #66 (line in Coconut source)

if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def binInt(lo: int, step: int, hi: int) -> BinInt:  #73 (line in Coconut source)
        """
    binInt :: Int -> Int -> Int -> BinInt
    -- from the least int, how many are in each bin, and an int that's above
    --  all of them: binInt(0, 5, 20) is 4 bins
    """  #73 (line in Coconut source)

        if step <= 0:  #80 (line in Coconut source)
            return error("binInt: nonpositive bin size")  #80 (line in Coconut source)
        if hi < lo:  #81 (line in Coconut source)
            return binInt(hi, step, lo)  #81 (line in Coconut source)
        return BinInt(lo, step, (hi - lo) // step)  #82 (line in Coconut source)


else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('0 lo, step, hi', {"lo": 'int', "step": 'int', "hi": 'int', "return": 'BinInt'})  #73 (line in Coconut source)
    def binInt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    binInt :: Int -> Int -> Int -> BinInt
    -- from the least int, how many are in each bin, and an int that's above
    --  all of them: binInt(0, 5, 20) is 4 bins
    """  #73 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #73 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #73 (line in Coconut source)
        while True:  #73 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
            if not _coconut_match_check_0:  #80 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("step" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_args[1]  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    step = _coconut_match_set_name_step  #80 (line in Coconut source)
                    if step <= 0:  #80 (line in Coconut source)

                        return _coconut_tail_call_of(error)("binInt: nonpositive bin size")  #80 (line in Coconut source)
                    else:  #80 (line in Coconut source)
                        _coconut_match_check_0 = False  #80 (line in Coconut source)

            if not _coconut_match_check_0:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("lo" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("step" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hi" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lo")  #81 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("step")  #81 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hi")  #81 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_0  #81 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_1  #81 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_2  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    lo = _coconut_match_set_name_lo  #81 (line in Coconut source)
                    step = _coconut_match_set_name_step  #81 (line in Coconut source)
                    hi = _coconut_match_set_name_hi  #81 (line in Coconut source)
                    if hi < lo:  #81 (line in Coconut source)

                        try:  #81 (line in Coconut source)
                            _coconut_tre_check_0 = binInt is _coconut_recursive_func_0  #81 (line in Coconut source)
                        except _coconut.NameError:  #81 (line in Coconut source)
                            _coconut_tre_check_0 = False  #81 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #81 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(hi, step, lo)  #81 (line in Coconut source)
                            continue  #81 (line in Coconut source)
                        else:  #81 (line in Coconut source)
                            return _coconut_tail_call_of(binInt)(hi, step, lo)  #81 (line in Coconut source)

                    else:  #81 (line in Coconut source)
                        _coconut_match_check_0 = False  #81 (line in Coconut source)

            if not _coconut_match_check_0:  #82 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #82 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("lo" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("step" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hi" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lo")  #82 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("step")  #82 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hi")  #82 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_3  #82 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_4  #82 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_5  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_0 = True  #82 (line in Coconut source)
                if _coconut_match_check_0:  #82 (line in Coconut source)
                    lo = _coconut_match_set_name_lo  #82 (line in Coconut source)
                    step = _coconut_match_set_name_step  #82 (line in Coconut source)
                    hi = _coconut_match_set_name_hi  #82 (line in Coconut source)

                    return BinInt(lo, step, (hi - lo) // step)  #82 (line in Coconut source)



            if _coconut_match_check_0 is False:  #73 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def binInt', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)
            return None  #73 (line in Coconut source)

    _coconut_recursive_func_0 = binInt  #73 (line in Coconut source)



if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def binIntN(lo: int, n: int, hi: int) -> BinInt:  #85 (line in Coconut source)
        """
    binIntN :: Int -> Int -> Int -> BinInt
    -- from the least int, how many bins there should be, and the greatest
    --  int. Those above the last one are in no bin if they're too few for
    --  another; and if there are more bins than ints, each int has one.
    """  #85 (line in Coconut source)

        if n <= 0:  #93 (line in Coconut source)
            return error("binIntN: nonpositive number of bins")  #93 (line in Coconut source)
        if hi < lo:  #94 (line in Coconut source)
            return binIntN(hi, n, lo)  #94 (line in Coconut source)
        _coconut_where_size_0 = min(n, hi - lo + 1)  #96 (line in Coconut source)


        return BinInt(lo, (hi - lo + 1) // _coconut_where_size_0, _coconut_where_size_0)  #95 (line in Coconut source)

else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('0 lo, n, hi', {"lo": 'int', "n": 'int', "hi": 'int', "return": 'BinInt'})  #85 (line in Coconut source)
    def binIntN(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    binIntN :: Int -> Int -> Int -> BinInt
    -- from the least int, how many bins there should be, and the greatest
    --  int. Those above the last one are in no bin if they're too few for
    --  another; and if there are more bins than ints, each int has one.
    """  #85 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #85 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #85 (line in Coconut source)
        while True:  #85 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #85 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
            if not _coconut_match_check_1:  #93 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("n" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[1]  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_1 = True  #93 (line in Coconut source)
                if _coconut_match_check_1:  #93 (line in Coconut source)
                    n = _coconut_match_set_name_n  #93 (line in Coconut source)
                    if n <= 0:  #93 (line in Coconut source)

                        return _coconut_tail_call_of(error)("binIntN: nonpositive number of bins")  #93 (line in Coconut source)
                    else:  #93 (line in Coconut source)
                        _coconut_match_check_1 = False  #93 (line in Coconut source)

            if not _coconut_match_check_1:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("lo" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hi" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lo")  #94 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #94 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hi")  #94 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_6  #94 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_7  #94 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_8  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_1 = True  #94 (line in Coconut source)
                if _coconut_match_check_1:  #94 (line in Coconut source)
                    lo = _coconut_match_set_name_lo  #94 (line in Coconut source)
                    n = _coconut_match_set_name_n  #94 (line in Coconut source)
                    hi = _coconut_match_set_name_hi  #94 (line in Coconut source)
                    if hi < lo:  #94 (line in Coconut source)

                        try:  #94 (line in Coconut source)
                            _coconut_tre_check_0 = binIntN is _coconut_recursive_func_1  #94 (line in Coconut source)
                        except _coconut.NameError:  #94 (line in Coconut source)
                            _coconut_tre_check_0 = False  #94 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #94 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(hi, n, lo)  #94 (line in Coconut source)
                            continue  #94 (line in Coconut source)
                        else:  #94 (line in Coconut source)
                            return _coconut_tail_call_of(binIntN)(hi, n, lo)  #94 (line in Coconut source)

                    else:  #94 (line in Coconut source)
                        _coconut_match_check_1 = False  #94 (line in Coconut source)

            if not _coconut_match_check_1:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("lo" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hi" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lo")  #95 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #95 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hi")  #95 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_9  #95 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_10  #95 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_11  #95 (line in Coconut source)
                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                        _coconut_match_check_1 = True  #95 (line in Coconut source)
                if _coconut_match_check_1:  #95 (line in Coconut source)
                    lo = _coconut_match_set_name_lo  #95 (line in Coconut source)
                    n = _coconut_match_set_name_n  #95 (line in Coconut source)
                    hi = _coconut_match_set_name_hi  #95 (line in Coconut source)

                    _coconut_where_size_0 = min(n, hi - lo + 1)  #96 (line in Coconut source)


                    return BinInt(lo, (hi - lo + 1) // _coconut_where_size_0, _coconut_where_size_0)  #95 (line in Coconut source)


            if _coconut_match_check_1 is False:  #85 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def binIntN', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)
            return None  #85 (line in Coconut source)

    _coconut_recursive_func_1 = binIntN  #85 (line in Coconut source)



if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def binIntStep(lo: int, step: int, n: int) -> BinInt:  #99 (line in Coconut source)
        """
    binIntStep :: Int -> Int -> Int -> BinInt
    -- from the least int, how many are in each bin, and how many bins there are
    """  #99 (line in Coconut source)

        if step <= 0:  #105 (line in Coconut source)
            return error("binIntStep: nonpositive bin size")  #105 (line in Coconut source)
        if n < 0:  #106 (line in Coconut source)
            return error("binIntStep: negative number of bins")  #106 (line in Coconut source)
        return BinInt(lo, step, n)  #107 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('0 lo, step, n', {"lo": 'int', "step": 'int', "n": 'int', "return": 'BinInt'})  #99 (line in Coconut source)
    def binIntStep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """
    binIntStep :: Int -> Int -> Int -> BinInt
    -- from the least int, how many are in each bin, and how many bins there are
    """  #99 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_2:  #105 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("step" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[1]  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_2 = True  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)
                step = _coconut_match_set_name_step  #105 (line in Coconut source)
                if step <= 0:  #105 (line in Coconut source)

                    return _coconut_tail_call_of(error)("binIntStep: nonpositive bin size")  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut_match_check_2 = False  #105 (line in Coconut source)

        if not _coconut_match_check_2:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #106 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_12  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_2 = True  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                n = _coconut_match_set_name_n  #106 (line in Coconut source)
                if n < 0:  #106 (line in Coconut source)

                    return _coconut_tail_call_of(error)("binIntStep: negative number of bins")  #106 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_2 = False  #106 (line in Coconut source)

        if not _coconut_match_check_2:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("lo" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("step" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lo")  #107 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("step")  #107 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #107 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_match_temp_13  #107 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_temp_14  #107 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_15  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_2 = True  #107 (line in Coconut source)
            if _coconut_match_check_2:  #107 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #107 (line in Coconut source)
                step = _coconut_match_set_name_step  #107 (line in Coconut source)
                n = _coconut_match_set_name_n  #107 (line in Coconut source)

                return BinInt(lo, step, n)  #107 (line in Coconut source)



        if _coconut_match_check_2 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def binIntStep', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




__all__ = ["BinInt", "binInt", "binIntN", "binIntStep"]  #110 (line in Coconut source)
