#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbd11f1db

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Statistics/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Types (the statistics package): confidence levels, p-values, and
estimates with their errors.

    estimateNormErr(2.5, 0.1)                 # 2.5 ± 0.1
    e = estimateFromInterval(2.5, (2.0, 3.5), cl95)
    confidenceInterval(e)                     # (2.0, 3.5)

A confidence level is stored as its significance level, 1 minus it, since
those that are used are near 1.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.deriving import deriving  #15 (line in Coconut source)
from prelude.base.deriving import Ord  #15 (line in Coconut source)
from prelude.base.deriving import Read  #15 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.show import ShowS  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.util import readable_function  #19 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #20 (line in Coconut source)
from prelude.Statistics.Distribution import quantile  #20 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import standard  #21 (line in Coconut source)
from prelude.Statistics.Internal import required  #22 (line in Coconut source)
from prelude.Statistics.Internal import shown  #22 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    Sample = _coconut.TypeAliasType("Sample", '_coconut.typing.Sequence[float]')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Sample = _coconut_type_alias('Sample', '_coconut.typing.Sequence[float]', _coconut.globals())  #25 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    WeightedSample = _coconut.TypeAliasType("WeightedSample", '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    WeightedSample = _coconut_type_alias('WeightedSample', '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]', _coconut.globals())  #26 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    Weights = _coconut.TypeAliasType("Weights", '_coconut.typing.Sequence[float]')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    Weights = _coconut_type_alias('Weights', '_coconut.typing.Sequence[float]', _coconut.globals())  #27 (line in Coconut source)



# Confidence levels:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_CL(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('significance',)  #33 (line in Coconut source)
        def __new__(cls, significance: '_coconut_typevar_A_0'):  #33 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def significance(self) -> '_coconut_typevar_A_0':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_CL(_coconut.NamedTuple("CL", [("significance", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class CL(_coconut_data_fields_CL[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    newtype CL a = CL a
    -- how likely an interval is to have the true value in it. They're ordered
    --  by that, so cl90 < cl95.
    """  #38 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('significance',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        significance: _coconut_typevar_A_0  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (significance,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    def __lt__(self, other: T.Any) -> bool:  #39 (line in Coconut source)
        return self.significance > other.significance  #39 (line in Coconut source)

    def __le__(self, other: T.Any) -> bool:  #40 (line in Coconut source)
        return self.significance >= other.significance  #40 (line in Coconut source)

    def __gt__(self, other: T.Any) -> bool:  #41 (line in Coconut source)
        return self.significance < other.significance  #41 (line in Coconut source)

    def __ge__(self, other: T.Any) -> bool:  #42 (line in Coconut source)
        return self.significance <= other.significance  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #44 (line in Coconut source)
        return _coconut_tail_call_of(shown(  #44 (line in Coconut source)
            "mkCLFromSignificance", self.significance)  #45 (line in Coconut source)
            )(d)  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('significance',))  #44 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def mkCL(p: float) -> CL[float]:  #49 (line in Coconut source)
    """
    mkCL :: (Ord a, Num a) => a -> CL a
    -- from the level itself, such as 0.95
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(required)("mkCL: probability is out of [0,1] range", mkCLE(p))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkCL)  #49 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def mkCLE(p: float) -> Maybe[CL[float]]:  #57 (line in Coconut source)
    """
    mkCLE :: (Ord a, Num a) => a -> Maybe (CL a)
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(mkCLFromSignificanceE)(1 - p)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkCLE)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def mkCLFromSignificance(p: float) -> CL[float]:  #64 (line in Coconut source)
    """
    mkCLFromSignificance :: (Ord a, Num a) => a -> CL a
    -- from 1 minus the level, such as 0.05
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(required)(  #69 (line in Coconut source)
        "mkCLFromSignificance: probability is out of [0,1] range",  #70 (line in Coconut source)
        mkCLFromSignificanceE(p))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkCLFromSignificance)  #64 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def mkCLFromSignificanceE(p: float) -> Maybe[CL[float]]:  #75 (line in Coconut source)
    """
    mkCLFromSignificanceE :: (Ord a, Num a) => a -> Maybe (CL a)
    """  #78 (line in Coconut source)
    if 0 <= p <= 1:  #79 (line in Coconut source)
        return _coconut_tail_call_of(Just)(CL(p))  #79 (line in Coconut source)
    return nothing  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkCLFromSignificanceE)  #75 (line in Coconut source)


readable_function(mkCLFromSignificance, 1)  #82 (line in Coconut source)


def confidenceLevel(cl: CL[float]) -> float:  #85 (line in Coconut source)
    """
    confidenceLevel :: Num a => CL a -> a
    """  #88 (line in Coconut source)
    return 1 - cl.significance  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(confidenceLevel)  #85 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #92 (line in Coconut source)

def significanceLevel(cl: CL[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #92 (line in Coconut source)
    """
    significanceLevel :: CL a -> a
    """  #95 (line in Coconut source)
    return cl.significance  #96 (line in Coconut source)


#: cl90, cl95, cl99 :: Fractional a => CL a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(significanceLevel)  #92 (line in Coconut source)


cl90: CL[float] = CL(0.10)  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
cl95: CL[float] = CL(0.05)  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
cl99: CL[float] = CL(0.01)  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


# P-values:


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #109 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    class _coconut_data_fields_PValue(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #109 (line in Coconut source)
        __match_args__ = ('p',)  #109 (line in Coconut source)
        def __new__(cls, p: '_coconut_typevar_A_2'):  #109 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #109 (line in Coconut source)
        @_coconut.property  #109 (line in Coconut source)
        def p(self) -> '_coconut_typevar_A_2':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    class _coconut_data_fields_PValue(_coconut.NamedTuple("PValue", [("p", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #109 (line in Coconut source)
        __slots__ = ()  #109 (line in Coconut source)
@deriving(Ord)  #108 (line in Coconut source)
class PValue(_coconut_data_fields_PValue[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #109 (line in Coconut source)
    """
    newtype PValue a = PValue a
    -- how likely something at least this far from what was expected is
    """  #113 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('p',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        p: _coconut_typevar_A_2  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)

    @_coconut_tco  #114 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #114 (line in Coconut source)
        return _coconut_tail_call_of(shown("mkPValue", self.p))(d)  #114 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p',))  #114 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #117 (line in Coconut source)

def pValue(p: PValue[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #117 (line in Coconut source)
    """
    pValue :: PValue a -> a
    """  #120 (line in Coconut source)
    return p.p  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pValue)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def mkPValue(p: float) -> PValue[float]:  #124 (line in Coconut source)
    """
    mkPValue :: (Ord a, Num a) => a -> PValue a
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(required)("mkPValue: probability is out of [0,1] range", mkPValueE(p))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkPValue)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def mkPValueE(p: float) -> Maybe[PValue[float]]:  #131 (line in Coconut source)
    """
    mkPValueE :: (Ord a, Num a) => a -> Maybe (PValue a)
    """  #134 (line in Coconut source)
    if 0 <= p <= 1:  #135 (line in Coconut source)
        return _coconut_tail_call_of(Just)(PValue(p))  #135 (line in Coconut source)
    return nothing  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkPValueE)  #131 (line in Coconut source)


readable_function(mkPValue, 1)  #138 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def nSigma(n: float) -> PValue[float]:  #141 (line in Coconut source)
    """
    nSigma :: Double -> PValue Double
    -- of a normal number that's n standard deviations from the mean, on
    --  either side
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(mkPValue)(2 * cumulative(standard, -n))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nSigma)  #141 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def nSigma1(n: float) -> PValue[float]:  #150 (line in Coconut source)
    """
    nSigma1 :: Double -> PValue Double
    -- on one side
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(mkPValue)(cumulative(standard, -n))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nSigma1)  #150 (line in Coconut source)


def getNSigma(p: PValue[float]) -> float:  #158 (line in Coconut source)
    """
    getNSigma :: PValue Double -> Double
    """  #161 (line in Coconut source)
    return -quantile(standard, pValue(p) / 2)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNSigma)  #158 (line in Coconut source)


def getNSigma1(p: PValue[float]) -> float:  #165 (line in Coconut source)
    """
    getNSigma1 :: PValue Double -> Double
    """  #168 (line in Coconut source)
    return -quantile(standard, pValue(p))  #169 (line in Coconut source)


# Estimates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNSigma1)  #165 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #176 (line in Coconut source)
if TYPE_CHECKING:  #176 (line in Coconut source)
    class _coconut_data_fields_NormalErr(_coconut.typing.Tuple['_coconut_typevar_A_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #176 (line in Coconut source)
        __match_args__ = ('normalError',)  #176 (line in Coconut source)
        def __new__(cls, normalError: '_coconut_typevar_A_4'):  #176 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #176 (line in Coconut source)
        @_coconut.property  #176 (line in Coconut source)
        def normalError(self) -> '_coconut_typevar_A_4':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    class _coconut_data_fields_NormalErr(_coconut.NamedTuple("NormalErr", [("normalError", '_coconut_typevar_A_4')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #176 (line in Coconut source)
        __slots__ = ()  #176 (line in Coconut source)
@deriving(Read)  #175 (line in Coconut source)
class NormalErr(_coconut_data_fields_NormalErr[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #176 (line in Coconut source)
    """
    newtype NormalErr a = NormalErr {normalError :: a}
    -- a standard deviation
    """  #180 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('normalError',)  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        normalError: _coconut_typevar_A_4  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (normalError,) = _coconut.data_field_getters(1)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)

    @_coconut_tco  #181 (line in Coconut source)
    def __scale__(self, k: T.Any) -> NormalErr[_coconut_typevar_A_4]:  #181 (line in Coconut source)
        return _coconut_tail_call_of(NormalErr)(abs(k) * self.normalError)  #181 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('normalError',))  #181 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #185 (line in Coconut source)
if TYPE_CHECKING:  #185 (line in Coconut source)
    class _coconut_data_fields_ConfInt(_coconut.typing.Tuple['_coconut_typevar_A_5', '_coconut_typevar_A_5', 'CL[float]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #185 (line in Coconut source)
        __match_args__ = ('confIntLDX', 'confIntUDX', 'confIntCL')  #185 (line in Coconut source)
        def __new__(cls, confIntLDX: '_coconut_typevar_A_5', confIntUDX: '_coconut_typevar_A_5', confIntCL: 'CL[float]'):  #185 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #185 (line in Coconut source)
        @_coconut.property  #185 (line in Coconut source)
        def confIntLDX(self) -> '_coconut_typevar_A_5':  #185 (line in Coconut source)
            raise _coconut.NotImplementedError()  #185 (line in Coconut source)
        @_coconut.property  #185 (line in Coconut source)
        def confIntUDX(self) -> '_coconut_typevar_A_5':  #185 (line in Coconut source)
            raise _coconut.NotImplementedError()  #185 (line in Coconut source)
        @_coconut.property  #185 (line in Coconut source)
        def confIntCL(self) -> 'CL[float]':  #185 (line in Coconut source)
            raise _coconut.NotImplementedError()  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    class _coconut_data_fields_ConfInt(_coconut.NamedTuple("ConfInt", [("confIntLDX", '_coconut_typevar_A_5'), ("confIntUDX", '_coconut_typevar_A_5'), ("confIntCL", 'CL[float]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #185 (line in Coconut source)
        __slots__ = ()  #185 (line in Coconut source)
@deriving(Read)  #184 (line in Coconut source)
class ConfInt(_coconut_data_fields_ConfInt[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #185 (line in Coconut source)
    """
    data ConfInt a = ConfInt {confIntLDX :: a, confIntUDX :: a, confIntCL :: CL Double}
    -- how far an interval goes below and above an estimate
    """  #189 (line in Coconut source)

    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('confIntLDX', 'confIntUDX', 'confIntCL')  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        confIntLDX: _coconut_typevar_A_5  #185 (line in Coconut source)
        confIntUDX: _coconut_typevar_A_5  #185 (line in Coconut source)
        confIntCL: CL[float]  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (confIntLDX, confIntUDX, confIntCL,) = _coconut.data_field_getters(3)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)

    @_coconut_tco  #191 (line in Coconut source)
    def __scale__(self, k: T.Any) -> ConfInt[_coconut_typevar_A_5]:  #191 (line in Coconut source)
        _coconut_where_a_0, _coconut_where_b_0 = (  #193 (line in Coconut source)
            abs(k) * T.cast(T.Any, self.confIntLDX),  #194 (line in Coconut source)
            abs(k) * T.cast(T.Any, self.confIntUDX))  #195 (line in Coconut source)
        _coconut_where_low_0, _coconut_where_high_0 = (_coconut_where_a_0, _coconut_where_b_0) if k >= 0 else (_coconut_where_b_0, _coconut_where_a_0)  #197 (line in Coconut source)


        return _coconut_tail_call_of(ConfInt)(_coconut_where_low_0, _coconut_where_high_0, self.confIntCL)  #192 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('confIntLDX', 'confIntUDX', 'confIntCL'))  #197 (line in Coconut source)

_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #201 (line in Coconut source)
if TYPE_CHECKING:  #201 (line in Coconut source)
    class _coconut_data_fields_Estimate(_coconut.typing.Tuple['_coconut_typevar_A_6', '_coconut_typevar_E_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_6]):  #201 (line in Coconut source)
        __match_args__ = ('estPoint', 'estError')  #201 (line in Coconut source)
        def __new__(cls, estPoint: '_coconut_typevar_A_6', estError: '_coconut_typevar_E_0'):  #201 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #201 (line in Coconut source)
        @_coconut.property  #201 (line in Coconut source)
        def estPoint(self) -> '_coconut_typevar_A_6':  #201 (line in Coconut source)
            raise _coconut.NotImplementedError()  #201 (line in Coconut source)
        @_coconut.property  #201 (line in Coconut source)
        def estError(self) -> '_coconut_typevar_E_0':  #201 (line in Coconut source)
            raise _coconut.NotImplementedError()  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    class _coconut_data_fields_Estimate(_coconut.NamedTuple("Estimate", [("estPoint", '_coconut_typevar_A_6'), ("estError", '_coconut_typevar_E_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_6]):  #201 (line in Coconut source)
        __slots__ = ()  #201 (line in Coconut source)
@deriving(Read)  #200 (line in Coconut source)
class Estimate(_coconut_data_fields_Estimate[_coconut_typevar_E_0, _coconut_typevar_A_6], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_6]):  #201 (line in Coconut source)
    """
    data Estimate e a = Estimate {estPoint :: a, estError :: e a}
    -- (E is the whole type of the error here, as in Estimate[NormalErr[float],
    --  float])
    """  #206 (line in Coconut source)

    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('estPoint', 'estError')  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        estPoint: _coconut_typevar_A_6  #201 (line in Coconut source)
        estError: _coconut_typevar_E_0  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (estPoint, estError,) = _coconut.data_field_getters(2)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)

    @_coconut_tco  #208 (line in Coconut source)
    def __scale__(self, k: T.Any) -> Estimate[_coconut_typevar_E_0, _coconut_typevar_A_6]:  #208 (line in Coconut source)
        return _coconut_tail_call_of(Estimate)(k * T.cast(T.Any, self.estPoint), scale(k, self.estError))  #209 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('estPoint', 'estError'))  #209 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #213 (line in Coconut source)
if TYPE_CHECKING:  #213 (line in Coconut source)
    class _coconut_data_fields_UpperLimit(_coconut.typing.Tuple['_coconut_typevar_A_7', 'CL[float]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #213 (line in Coconut source)
        __match_args__ = ('upperLimit', 'ulConfidenceLevel')  #213 (line in Coconut source)
        def __new__(cls, upperLimit: '_coconut_typevar_A_7', ulConfidenceLevel: 'CL[float]'):  #213 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #213 (line in Coconut source)
        @_coconut.property  #213 (line in Coconut source)
        def upperLimit(self) -> '_coconut_typevar_A_7':  #213 (line in Coconut source)
            raise _coconut.NotImplementedError()  #213 (line in Coconut source)
        @_coconut.property  #213 (line in Coconut source)
        def ulConfidenceLevel(self) -> 'CL[float]':  #213 (line in Coconut source)
            raise _coconut.NotImplementedError()  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    class _coconut_data_fields_UpperLimit(_coconut.NamedTuple("UpperLimit", [("upperLimit", '_coconut_typevar_A_7'), ("ulConfidenceLevel", 'CL[float]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #213 (line in Coconut source)
        __slots__ = ()  #213 (line in Coconut source)
@deriving(Read)  #212 (line in Coconut source)
class UpperLimit(_coconut_data_fields_UpperLimit[_coconut_typevar_A_7], _coconut.typing.Generic[_coconut_typevar_A_7]):  #213 (line in Coconut source)
    """
    data UpperLimit a = UpperLimit {upperLimit :: a, ulConfidenceLevel :: CL Double}
    """  #216 (line in Coconut source)


    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('upperLimit', 'ulConfidenceLevel')  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        upperLimit: _coconut_typevar_A_7  #213 (line in Coconut source)
        ulConfidenceLevel: CL[float]  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (upperLimit, ulConfidenceLevel,) = _coconut.data_field_getters(2)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('upperLimit', 'ulConfidenceLevel'))  #213 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #220 (line in Coconut source)
if TYPE_CHECKING:  #220 (line in Coconut source)
    class _coconut_data_fields_LowerLimit(_coconut.typing.Tuple['_coconut_typevar_A_8', 'CL[float]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_8]):  #220 (line in Coconut source)
        __match_args__ = ('lowerLimit', 'llConfidenceLevel')  #220 (line in Coconut source)
        def __new__(cls, lowerLimit: '_coconut_typevar_A_8', llConfidenceLevel: 'CL[float]'):  #220 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #220 (line in Coconut source)
        @_coconut.property  #220 (line in Coconut source)
        def lowerLimit(self) -> '_coconut_typevar_A_8':  #220 (line in Coconut source)
            raise _coconut.NotImplementedError()  #220 (line in Coconut source)
        @_coconut.property  #220 (line in Coconut source)
        def llConfidenceLevel(self) -> 'CL[float]':  #220 (line in Coconut source)
            raise _coconut.NotImplementedError()  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    class _coconut_data_fields_LowerLimit(_coconut.NamedTuple("LowerLimit", [("lowerLimit", '_coconut_typevar_A_8'), ("llConfidenceLevel", 'CL[float]')]), _coconut.typing.Generic[_coconut_typevar_A_8]):  #220 (line in Coconut source)
        __slots__ = ()  #220 (line in Coconut source)
@deriving(Read)  #219 (line in Coconut source)
class LowerLimit(_coconut_data_fields_LowerLimit[_coconut_typevar_A_8], _coconut.typing.Generic[_coconut_typevar_A_8]):  #220 (line in Coconut source)
    """
    data LowerLimit a = LowerLimit {lowerLimit :: a, llConfidenceLevel :: CL Double}
    """  #223 (line in Coconut source)


    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('lowerLimit', 'llConfidenceLevel')  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        lowerLimit: _coconut_typevar_A_8  #220 (line in Coconut source)
        llConfidenceLevel: CL[float]  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lowerLimit, llConfidenceLevel,) = _coconut.data_field_getters(2)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lowerLimit', 'llConfidenceLevel'))  #220 (line in Coconut source)

_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def scale(k: T.Any, e: _coconut_typevar_E_1) -> _coconut_typevar_E_1:  #226 (line in Coconut source)
    """
    scale :: (Scale e, Ord a, Num a) => a -> e a -> e a
    -- an estimate or an error of something k times as big, overridden by the
    --  __scale__ method
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(method(e, "__scale__"))(k)  #232 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #226 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #241 (line in Coconut source)
def estimateNormErr(x: _coconut_typevar_A_9, dx: _coconut_typevar_A_9) -> Estimate[NormalErr[_coconut_typevar_A_9], _coconut_typevar_A_9]:  #238 (line in Coconut source)
    """
    estimateNormErr, (±) :: a -> a -> Estimate NormalErr a
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(Estimate)(x, NormalErr(dx))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(estimateNormErr)  #238 (line in Coconut source)


_coconut_op_Ub1 = estimateNormErr  #245 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def estimateFromErr(x: _coconut_typevar_A_10, errors: (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_A_10]), cl: CL[float]) -> Estimate[ConfInt[_coconut_typevar_A_10], _coconut_typevar_A_10]:  #248 (line in Coconut source)
    """
    estimateFromErr :: a -> (a, a) -> CL Double -> Estimate ConfInt a
    -- given how far the interval goes below and above x
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(Estimate)(x, ConfInt(errors[0], errors[1], cl))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(estimateFromErr)  #248 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def estimateFromInterval(  #256 (line in Coconut source)
    x: float,  #257 (line in Coconut source)
    interval: (_coconut.typing.Tuple[float, float]),  #258 (line in Coconut source)
    cl: CL[float]  #259 (line in Coconut source)
    ) -> Estimate[ConfInt[float], float]:  #260 (line in Coconut source)
    """
    estimateFromInterval :: Num a => a -> (a, a) -> CL Double -> Estimate ConfInt a
    -- given the interval
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(Estimate)(x, ConfInt(x - interval[0], interval[1] - x, cl))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(estimateFromInterval)  #256 (line in Coconut source)


def confidenceInterval(e: Estimate[ConfInt[float], float]) -> (_coconut.typing.Tuple[float, float]):  #268 (line in Coconut source)
    """
    confidenceInterval :: Num a => Estimate ConfInt a -> (a, a)
    """  #271 (line in Coconut source)
    return (e.estPoint - e.estError.confIntLDX, e.estPoint + e.estError.confIntUDX)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(confidenceInterval)  #268 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #275 (line in Coconut source)

def asymErrors(e: Estimate[ConfInt[_coconut_typevar_A_11], _coconut_typevar_A_11]) -> (_coconut.typing.Tuple[_coconut_typevar_A_11, _coconut_typevar_A_11]):  #275 (line in Coconut source)
    """
    asymErrors :: Estimate ConfInt a -> (a, a)
    """  #278 (line in Coconut source)
    return (e.estError.confIntLDX, e.estError.confIntUDX)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asymErrors)  #275 (line in Coconut source)


__all__ = [  #282 (line in Coconut source)
    "CL",  #283 (line in Coconut source)
    "mkCL",  #284 (line in Coconut source)
    "mkCLE",  #285 (line in Coconut source)
    "mkCLFromSignificance",  #286 (line in Coconut source)
    "mkCLFromSignificanceE",  #287 (line in Coconut source)
    "confidenceLevel",  #288 (line in Coconut source)
    "significanceLevel",  #289 (line in Coconut source)
    "cl90",  #290 (line in Coconut source)
    "cl95",  #291 (line in Coconut source)
    "cl99",  #292 (line in Coconut source)
    "PValue",  #293 (line in Coconut source)
    "pValue",  #294 (line in Coconut source)
    "mkPValue",  #295 (line in Coconut source)
    "mkPValueE",  #296 (line in Coconut source)
    "nSigma",  #297 (line in Coconut source)
    "nSigma1",  #298 (line in Coconut source)
    "getNSigma",  #299 (line in Coconut source)
    "getNSigma1",  #300 (line in Coconut source)
    "NormalErr",  #301 (line in Coconut source)
    "ConfInt",  #302 (line in Coconut source)
    "Estimate",  #303 (line in Coconut source)
    "UpperLimit",  #304 (line in Coconut source)
    "LowerLimit",  #305 (line in Coconut source)
    "scale",  #306 (line in Coconut source)
    "estimateNormErr", "_coconut_op_Ub1",  #307 (line in Coconut source)
    "estimateFromErr",  #309 (line in Coconut source)
    "estimateFromInterval",  #310 (line in Coconut source)
    "confidenceInterval",  #311 (line in Coconut source)
    "asymErrors",  #312 (line in Coconut source)
    "Sample",  #313 (line in Coconut source)
    "WeightedSample",  #314 (line in Coconut source)
    "Weights"]  #315 (line in Coconut source)
