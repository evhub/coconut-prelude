#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8810fc1f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Statistics/Distribution/Hypergeometric.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Distribution.Hypergeometric (the statistics package): the
hypergeometric distribution, of how many of some things that are taken from a
population are of one kind.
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

from prelude.base.show import ShowS  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.util import readable_function  #11 (line in Coconut source)
from prelude.Numeric.SpecFunctions import choose  #12 (line in Coconut source)
from prelude.Numeric.SpecFunctions import logChoose  #12 (line in Coconut source)
from prelude.Statistics.Distribution import DiscreteDistr  #13 (line in Coconut source)
from prelude.Statistics.Distribution import sumProbabilities  #13 (line in Coconut source)
from prelude.Statistics.Distribution import summedEntropy  #13 (line in Coconut source)
from prelude.Statistics.Internal import required  #18 (line in Coconut source)
from prelude.Statistics.Internal import shown  #18 (line in Coconut source)


class HypergeometricDistribution(_coconut.NamedTuple("HypergeometricDistribution", [("hdM", 'int'), ("hdL", 'int'), ("hdK", 'int')]), DiscreteDistr):  #21 (line in Coconut source)
    """
    data HypergeometricDistribution = HD {hdM :: Int, hdL :: Int, hdK :: Int}
    """  #24 (line in Coconut source)

    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('hdM', 'hdL', 'hdK')  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        hdM: int  #21 (line in Coconut source)
        hdL: int  #21 (line in Coconut source)
        hdK: int  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hdM, hdL, hdK,) = _coconut.data_field_getters(3)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

    def _bounds(self) -> (_coconut.typing.Tuple[int, int]):  #26 (line in Coconut source)
        return (max(0, self.hdM + self.hdK - self.hdL), min(self.hdM, self.hdK))  #27 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __probability__(self, n: int) -> float:  #30 (line in Coconut source)
        _coconut_where_m_0, _coconut_where_l_0, _coconut_where_k_0 = self.hdM, self.hdL, self.hdK  #36 (line in Coconut source)
        _coconut_where_low_0, _coconut_where_high_0 = self._bounds()  #37 (line in Coconut source)

        if not _coconut_where_low_0 <= n <= _coconut_where_high_0:  #33 (line in Coconut source)
            return 0.0  #33 (line in Coconut source)
        if _coconut_where_l_0 < 1000:  #33 (line in Coconut source)
            return choose(_coconut_where_m_0, n) * choose(_coconut_where_l_0 - _coconut_where_m_0, _coconut_where_k_0 - n) / choose(_coconut_where_l_0, _coconut_where_k_0)  #33 (line in Coconut source)
        return _coconut_tail_call_of(_math.exp)(self.__logProbability__(n))  #34 (line in Coconut source)


    def __logProbability__(self, n: int) -> float:  #39 (line in Coconut source)
        _coconut_where_m_1, _coconut_where_l_1, _coconut_where_k_1 = self.hdM, self.hdL, self.hdK  #45 (line in Coconut source)
        _coconut_where_low_1, _coconut_where_high_1 = self._bounds()  #46 (line in Coconut source)

        return (  #40 (line in Coconut source)
            -_math.inf  #41 (line in Coconut source)
            if not _coconut_where_low_1 <= n <= _coconut_where_high_1 else  #42 (line in Coconut source)
            logChoose(_coconut_where_m_1, n) + logChoose(_coconut_where_l_1 - _coconut_where_m_1, _coconut_where_k_1 - n) - logChoose(_coconut_where_l_1, _coconut_where_k_1))  #43 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __cumulative__(self, x: float) -> float:  #48 (line in Coconut source)
        _coconut_where_low_2, _coconut_where_high_2 = self._bounds()  #56 (line in Coconut source)

        if x < _coconut_where_low_2:  #54 (line in Coconut source)
            return 0.0  #54 (line in Coconut source)
        if x >= _coconut_where_high_2:  #54 (line in Coconut source)
            return 1.0  #54 (line in Coconut source)
        return _coconut_tail_call_of(sumProbabilities)(self, _coconut_where_low_2, _math.floor(x))  #54 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __complCumulative__(self, x: float) -> float:  #58 (line in Coconut source)
        _coconut_where_low_3, _coconut_where_high_3 = self._bounds()  #66 (line in Coconut source)

        if x < _coconut_where_low_3:  #64 (line in Coconut source)
            return 1.0  #64 (line in Coconut source)
        if x >= _coconut_where_high_3:  #64 (line in Coconut source)
            return 0.0  #64 (line in Coconut source)
        return _coconut_tail_call_of(sumProbabilities)(self, _math.floor(x) + 1, _coconut_where_high_3)  #64 (line in Coconut source)


    def __mean__(self) -> float:  #68 (line in Coconut source)
        return self.hdK * self.hdM / self.hdL  #68 (line in Coconut source)


    def __variance__(self) -> float:  #70 (line in Coconut source)
        _coconut_where_l_2, _coconut_where_k_2 = self.hdL, self.hdK  #72 (line in Coconut source)
        _coconut_where_p_0 = self.hdM / _coconut_where_l_2  #73 (line in Coconut source)

        return 0.0 if _coconut_where_l_2 == 1 else _coconut_where_k_2 * _coconut_where_p_0 * (1 - _coconut_where_p_0) * (_coconut_where_l_2 - _coconut_where_k_2) / (_coconut_where_l_2 - 1)  #71 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __entropy__(self) -> float:  #75 (line in Coconut source)
        return _coconut_tail_call_of(summedEntropy)(self, *self._bounds())  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #77 (line in Coconut source)
        return _coconut_tail_call_of(shown("hypergeometric", *self))(d)  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hdM', 'hdL', 'hdK'))  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def hypergeometric(m: int, l: int, k: int) -> HypergeometricDistribution:  #80 (line in Coconut source)
    """
    hypergeometric :: Int -> Int -> Int -> HypergeometricDistribution
    -- m of the l things are of this kind, and k things are taken
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(required)(  #85 (line in Coconut source)
        f"hypergeometric: m={m} l={l} k={k} should hold: l>0 & m in [0,l] & k in (0,l]",  #86 (line in Coconut source)
        hypergeometricE(m, l, k))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hypergeometric)  #80 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def hypergeometricE(m: int, l: int, k: int) -> Maybe[HypergeometricDistribution]:  #91 (line in Coconut source)
    """
    hypergeometricE :: Int -> Int -> Int -> Maybe HypergeometricDistribution
    """  #94 (line in Coconut source)
    if l > 0 and 0 <= m <= l and 0 < k <= l:  #97 (line in Coconut source)
        return _coconut_tail_call_of(Just)(HypergeometricDistribution(m, l, k))  #96 (line in Coconut source)
    return nothing  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hypergeometricE)  #91 (line in Coconut source)


readable_function(hypergeometric, 3)  #102 (line in Coconut source)


__all__ = [  #105 (line in Coconut source)
    "hypergeometric",  #106 (line in Coconut source)
    "HypergeometricDistribution",  #107 (line in Coconut source)
    "hypergeometricE"]  #108 (line in Coconut source)
