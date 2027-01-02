#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xacf22b17

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Internal/Gauss.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Internal.Gauss: a population by standard deviations from its mean, which
`gauss` shows.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import math  #6 (line in Coconut source)

from prelude.Granite.Format import fixed  #8 (line in Coconut source)
from prelude.Granite.Internal.Util import eps  #9 (line in Coconut source)


class Standard(_coconut.NamedTuple("Standard", [("mean", 'float'), ("sigma", 'float'), ("zs", '_coconut.typing.Sequence[float]'), ("marks", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]'), ("low", 'float'), ("high", 'float'), ("spread", 'float')])):  #12 (line in Coconut source)
    """
    A population's mean and standard deviation; how many of those each of it and each
    mark is from the mean; where the axis starts and ends; and how wide each one's part
    of the density is.
    """  #25 (line in Coconut source)

    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('mean', 'sigma', 'zs', 'marks', 'low', 'high', 'spread')  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        mean: float  #12 (line in Coconut source)
        sigma: float  #12 (line in Coconut source)
        zs: _coconut.typing.Sequence[float]  #12 (line in Coconut source)
        marks: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]  #12 (line in Coconut source)
        low: float  #12 (line in Coconut source)
        high: float  #12 (line in Coconut source)
        spread: float  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mean, sigma, zs, marks, low, high, spread,) = _coconut.data_field_getters(7)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

    def density(self, at: float) -> float:  #27 (line in Coconut source)
        """How dense the population is there."""  #28 (line in Coconut source)
        return sum((math.exp(-((at - z)**2) / (2 * self.spread**2)) for z in self.zs)) / (  #29 (line in Coconut source)
            max(1, len(self.zs)) * self.spread * math.sqrt(2 * math.pi))  #30 (line in Coconut source)


    def is_highest(self, z: float) -> bool:  #33 (line in Coconut source)
        """Whether a mark is the highest one (and not below the mean)."""  #34 (line in Coconut source)
        return z >= max([0, *(mark for _, mark in self.marks)]) - eps  #35 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mean', 'sigma', 'zs', 'marks', 'low', 'high', 'spread'))  #35 (line in Coconut source)

def standard(population: _coconut.typing.Sequence[float], markers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]) -> Standard:  #38 (line in Coconut source)
    """Numbers for `gauss`."""  #39 (line in Coconut source)
    _coconut_where_n_0 = len(population)  #41 (line in Coconut source)
    _coconut_where_mean_0 = sum(population) / max(1, _coconut_where_n_0)  #42 (line in Coconut source)
    _coconut_where_sigma_0 = _deviation(population)  #43 (line in Coconut source)
    _coconut_where_zs_0 = [(v - _coconut_where_mean_0) / _coconut_where_sigma_0 for v in population]  #44 (line in Coconut source)
    _coconut_where_marks_0 = [(name, (v - _coconut_where_mean_0) / _coconut_where_sigma_0) for name, v in markers]  #45 (line in Coconut source)
    _coconut_where_everything_0 = [*_coconut_where_zs_0, *(z for _, z in _coconut_where_marks_0)]  #46 (line in Coconut source)
    _coconut_where_low_0 = min([0, *_coconut_where_everything_0])  #47 (line in Coconut source)
    _coconut_where_high_0 = max([1, *_coconut_where_everything_0])  #48 (line in Coconut source)
    _coconut_where_room_0 = (_coconut_where_high_0 - _coconut_where_low_0) * 0.06 + 1e-9  #49 (line in Coconut source)
    _coconut_where_spread_0 = max(1e-6, 1.06 * _deviation(_coconut_where_zs_0) * max(1, _coconut_where_n_0)**-0.2)  #50 (line in Coconut source)


    return Standard(_coconut_where_mean_0, _coconut_where_sigma_0, _coconut_where_zs_0, _coconut_where_marks_0, _coconut_where_low_0 - _coconut_where_room_0, _coconut_where_high_0 + _coconut_where_room_0, _coconut_where_spread_0)  #40 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(standard)  #38 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _deviation(xs: _coconut.typing.Sequence[float]) -> float:  #53 (line in Coconut source)
    _coconut_where_mean_1 = sum(xs) / max(1, len(xs))  #55 (line in Coconut source)


    return _coconut_tail_call_of(math.sqrt)(max(eps, sum(((x - _coconut_where_mean_1)**2 for x in xs)) / max(1, len(xs) - 1)))  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deviation)  #53 (line in Coconut source)


def sigmas(z: float) -> str:  #58 (line in Coconut source)
    """Such as 1.5σ."""  #59 (line in Coconut source)
    return fixed(1, z) + "σ"  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sigmas)  #58 (line in Coconut source)


def wrapped(n: int) -> int:  #63 (line in Coconut source)
    """A number as Haskell's Int has it, in 64 bits."""  #64 (line in Coconut source)
    return (n + 2**63) % 2**64 - 2**63  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapped)  #63 (line in Coconut source)


__all__ = [  #68 (line in Coconut source)
    "sigmas",  #69 (line in Coconut source)
    "Standard",  #70 (line in Coconut source)
    "standard",  #71 (line in Coconut source)
    "wrapped"]  #72 (line in Coconut source)
