#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3bec092d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Statistics/Test/Levene.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Test.Levene (the statistics package): Levene's test, of whether
several samples have the same variance, which don't have to be normally
distributed.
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



import math as _math  #7 (line in Coconut source)

from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.Data.Vector import Vector  #10 (line in Coconut source)
from prelude.Statistics.Distribution import complCumulative  #11 (line in Coconut source)
from prelude.Statistics.Distribution.FDistribution import FDistribution  #12 (line in Coconut source)
from prelude.Statistics.Distribution.FDistribution import fDistribution  #12 (line in Coconut source)
from prelude.Statistics.Quantile import median  #13 (line in Coconut source)
from prelude.Statistics.Quantile import medianUnbiased  #13 (line in Coconut source)
from prelude.Statistics.Sample import mean  #14 (line in Coconut source)
from prelude.Statistics.Test.Types import Test  #15 (line in Coconut source)
from prelude.Statistics.Types import mkPValue  #16 (line in Coconut source)


class _coconut_union_Center(_coconut.union_base):  #19 (line in Coconut source)
    """
    data Center = Mean | Median | Trimmed Double
    -- what a sample's numbers are far from: its mean, its median, or its mean
    --  without this proportion of them at each end
    """  #24 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Mean], _coconut.typing.Type[Median], _coconut.typing.Type[Trimmed]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Center]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('Mean', 'Median', 'Trimmed')  #19 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Center = _coconut.class_named(_coconut_py_str('Center'))(_coconut_union_Center)  #19 (line in Coconut source)
class Mean(_coconut_union_Center, _coconut.collections.namedtuple("Mean", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class Median(_coconut_union_Center, _coconut.collections.namedtuple("Median", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class Trimmed(_coconut_union_Center, _coconut.NamedTuple("Trimmed", [("proportion", 'float')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('proportion',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        proportion: float  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (proportion,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('proportion',))  #27 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    Center = Mean | Median | Trimmed  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_Center.__union_variants__ = (Mean, Median, Trimmed)  #19 (line in Coconut source)
    _coconut_union_Center.__union__ = _coconut_union_Center  #19 (line in Coconut source)
    Center = _coconut_union_Center  #19 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def _distances(center: Center, xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #30 (line in Coconut source)
        """How far each number that's used is from the center."""  #30 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #30 (line in Coconut source)
            if _coconut.isinstance(center, Mean) or _coconut.isinstance(center, Median) or _coconut.isinstance(center, Trimmed):  #30 (line in Coconut source)
                pass  #30 (line in Coconut source)
            else:  #30 (line in Coconut source)
                _coconut.match_must_be_total(center)  #30 (line in Coconut source)
        if _coconut.isinstance(center, Mean):  #33 (line in Coconut source)
            return _far_from(mean(xs), xs)  #33 (line in Coconut source)
        if _coconut.isinstance(center, Median):  #34 (line in Coconut source)
            return _far_from(median(medianUnbiased, xs), xs)  #34 (line in Coconut source)
        if _coconut.isinstance(center, Trimmed):  #35 (line in Coconut source)
            p = center.proportion  #35 (line in Coconut source)
            if 0 <= p < 0.5:  #35 (line in Coconut source)
                cut = _math.ceil(p * len(xs))  #36 (line in Coconut source)
                middle = sorted(xs)[cut:len(xs) - cut]  #37 (line in Coconut source)
                return _far_from(mean(middle), middle)  #38 (line in Coconut source)
        if _coconut.isinstance(center, Trimmed):  #39 (line in Coconut source)
            return error(  #39 (line in Coconut source)
                "Statistics.Test.Levene: trimming: proportion must be between 0 and 0.5")  #40 (line in Coconut source)


        raise _coconut.NotImplementedError  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    @_coconut_match_params('1 center, xs', {"center": 'Center', "xs": '_coconut.typing.Sequence[float]', "return": 'Vector[float]'})  #30 (line in Coconut source)
    def _distances(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
        """How far each number that's used is from the center."""  #30 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #30 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #30 (line in Coconut source)
        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #33 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #33 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Mean):  #33 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Mean and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Mean, 'Mean', 0)  #33 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #33 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #33 (line in Coconut source)
                        if not _coconut_match_kwargs:  #33 (line in Coconut source)
                            _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #33 (line in Coconut source)

                return _coconut_tail_call_of(_far_from)(mean(xs), xs)  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #34 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #34 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Median):  #34 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Median and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Median, 'Median', 0)  #34 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #34 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #34 (line in Coconut source)
                        if not _coconut_match_kwargs:  #34 (line in Coconut source)
                            _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #34 (line in Coconut source)

                return _coconut_tail_call_of(_far_from)(median(medianUnbiased, xs), xs)  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #35 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Trimmed):  #35 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Trimmed and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Trimmed, 'Trimmed', 1)  #35 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #35 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #35 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_8[0]  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                p = _coconut_match_set_name_p  #35 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #35 (line in Coconut source)
                if 0 <= p < 0.5:  #35 (line in Coconut source)

                    cut = _math.ceil(p * len(xs))  #36 (line in Coconut source)
                    middle = sorted(xs)[cut:len(xs) - cut]  #37 (line in Coconut source)
                    return _coconut_tail_call_of(_far_from)(mean(middle), middle)  #38 (line in Coconut source)
                else:  #35 (line in Coconut source)
                    _coconut_match_check_0 = False  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2:  #39 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Trimmed):  #39 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Trimmed and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Trimmed, 'Trimmed', 1)  #39 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #39 (line in Coconut source)
                    "Statistics.Test.Levene: trimming: proportion must be between 0 and 0.5")  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #30 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _distances', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)




def _far_from(center: float, xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #44 (line in Coconut source)
    return tuple(  #44 (line in Coconut source)
        (abs(x - center) for x in xs))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_far_from)  #44 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def levenesTest(center: Center, samples: _coconut.typing.Sequence[_coconut.typing.Sequence[float]]) -> Either[str, Test[FDistribution]]:  #49 (line in Coconut source)
    """
    levenesTest :: Vector v Double => Center -> [v Double] -> Either String (Test FDistribution)
    -- Left with what's wrong with the samples, if there are fewer than two, or
    --  they don't vary
    """  #54 (line in Coconut source)
    if len(samples) < 2:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Left)("At least two samples required")  #56 (line in Coconut source)
    distances = [_distances(center, xs) for xs in samples]  #57 (line in Coconut source)
    n, k = sum(map(len, distances)), len(samples)  #58 (line in Coconut source)
    middles = list(map(mean, distances))  #59 (line in Coconut source)
    middle = sum((m * len(zs) for m, zs in zip(middles, distances))) / n  #60 (line in Coconut source)
    between = sum((len(zs) * (m - middle)**2 for m, zs in zip(middles, distances)))  #61 (line in Coconut source)
    within = sum(((z - m)**2 for m, zs in zip(middles, distances) for z in zs))  #62 (line in Coconut source)
    if not 0 < within < _math.inf:  #63 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Invalid denominator in W-statistic calculation")  #64 (line in Coconut source)
    w, d = (n - k) / (k - 1) * (between / within), fDistribution(k - 1, n - k)  #65 (line in Coconut source)
    return _coconut_tail_call_of(Right)(Test(mkPValue(complCumulative(d, w)), w, d))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(levenesTest)  #49 (line in Coconut source)


__all__ = [  #69 (line in Coconut source)
    "Center",  #70 (line in Coconut source)
    "Mean",  #71 (line in Coconut source)
    "Median",  #72 (line in Coconut source)
    "Trimmed",  #73 (line in Coconut source)
    "levenesTest"]  #74 (line in Coconut source)
