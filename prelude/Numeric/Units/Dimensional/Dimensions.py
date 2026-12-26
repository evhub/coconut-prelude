#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe56b3306

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Numeric/Units/Dimensional/Dimensions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Units.Dimensional.Dimensions (the dimensional package): what kind of
thing is measured, as powers of the seven base dimensions.

A Dim is a dimension as a value, Haskell's Dimension', and a subclass of
Dimension is one as a type, which a Quantity's type has:

    class DVelocity(Dimension):
        dim = Dim(length=1, time=-1)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
from fractions import Fraction as _Fraction  #13 (line in Coconut source)

from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.util import unalias  #16 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_Dim(_coconut.data_ops, _coconut.NamedTuple("Dim", [("length", 'int'), ("mass", 'int'), ("time", 'int'), ("electricCurrent", 'int'), ("thermodynamicTemperature", 'int'), ("amountOfSubstance", 'int'), ("luminousIntensity", 'int')])):  #19 (line in Coconut source)
        pass  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_data_fields_Dim = _coconut.NamedTuple("Dim", [("length", 'int'), ("mass", 'int'), ("time", 'int'), ("electricCurrent", 'int'), ("thermodynamicTemperature", 'int'), ("amountOfSubstance", 'int'), ("luminousIntensity", 'int')])  #19 (line in Coconut source)
class Dim(_coconut_data_fields_Dim):  #19 (line in Coconut source)
    """
    data Dimension' = Dim' Int Int Int Int Int Int Int
    -- which are combined with *, /, and **
    """  #31 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('length', 'mass', 'time', 'electricCurrent', 'thermodynamicTemperature', 'amountOfSubstance', 'luminousIntensity')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        length: int  #19 (line in Coconut source)
        mass: int  #19 (line in Coconut source)
        time: int  #19 (line in Coconut source)
        electricCurrent: int  #19 (line in Coconut source)
        thermodynamicTemperature: int  #19 (line in Coconut source)
        amountOfSubstance: int  #19 (line in Coconut source)
        luminousIntensity: int  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (length, mass, time, electricCurrent, thermodynamicTemperature, amountOfSubstance, luminousIntensity,) = _coconut.data_field_getters(7)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    def __new__(cls,  #19 (line in Coconut source)
        length: int=0,  #20 (line in Coconut source)
        mass: int=0,  #21 (line in Coconut source)
        time: int=0,  #22 (line in Coconut source)
        electricCurrent: int=0,  #23 (line in Coconut source)
        thermodynamicTemperature: int=0,  #24 (line in Coconut source)
        amountOfSubstance: int=0,  #25 (line in Coconut source)
        luminousIntensity: int=0):  #26 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (length, mass, time, electricCurrent, thermodynamicTemperature, amountOfSubstance, luminousIntensity))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #19 (line in Coconut source)
        _field_defaults = {"length": __new__.__defaults__[0], "mass": __new__.__defaults__[1], "time": __new__.__defaults__[2], "electricCurrent": __new__.__defaults__[3], "thermodynamicTemperature": __new__.__defaults__[4], "amountOfSubstance": __new__.__defaults__[5], "luminousIntensity": __new__.__defaults__[6]}  #19 (line in Coconut source)

    def __mul__(self, other: Dim) -> Dim:  # type: ignore[override]  #32 (line in Coconut source)
        return Dim(*map((_coconut.operator.add), self, other))  # type: ignore[override]  #32 (line in Coconut source)


    def __truediv__(self, other: Dim) -> Dim:  #34 (line in Coconut source)
        return Dim(*map((_coconut_minus), self, other))  #34 (line in Coconut source)


    def __pow__(self, n: int) -> Dim:  #36 (line in Coconut source)
        return Dim(*map((_coconut_complex_partial(_coconut.operator.mul, {1: n}, 2, ())), self))  #36 (line in Coconut source)


    def __mappend__(self, other: Dim) -> Dim:  #38 (line in Coconut source)
        return self * other  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __mempty__() -> Dim:  #41 (line in Coconut source)
        return Dim()  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('length', 'mass', 'time', 'electricCurrent', 'thermodynamicTemperature', 'amountOfSubstance', 'luminousIntensity'))  #41 (line in Coconut source)

class Dimension():  #44 (line in Coconut source)
    """
    data Dimension
    -- the base class of dimensions as types, whose attribute dim is the value
    """  #48 (line in Coconut source)
    dim: T.ClassVar[Dim] = Dim()  #49 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #49 (line in Coconut source)

class DOne(Dimension):  #52 (line in Coconut source)
    """What a plain number has."""  #53 (line in Coconut source)
    dim = Dim()  #54 (line in Coconut source)


class DLength(Dimension):  #57 (line in Coconut source)
    dim = Dim(length=1)  #58 (line in Coconut source)


class DMass(Dimension):  #61 (line in Coconut source)
    dim = Dim(mass=1)  #62 (line in Coconut source)


class DTime(Dimension):  #65 (line in Coconut source)
    dim = Dim(time=1)  #66 (line in Coconut source)


class DElectricCurrent(Dimension):  #69 (line in Coconut source)
    dim = Dim(electricCurrent=1)  #70 (line in Coconut source)


class DThermodynamicTemperature(Dimension):  #73 (line in Coconut source)
    dim = Dim(thermodynamicTemperature=1)  #74 (line in Coconut source)


class DAmountOfSubstance(Dimension):  #77 (line in Coconut source)
    dim = Dim(amountOfSubstance=1)  #78 (line in Coconut source)


class DLuminousIntensity(Dimension):  #81 (line in Coconut source)
    dim = Dim(luminousIntensity=1)  #82 (line in Coconut source)


dOne: Dim = DOne.dim  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
dLength: Dim = DLength.dim  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
dMass: Dim = DMass.dim  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
dTime: Dim = DTime.dim  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
dElectricCurrent: Dim = DElectricCurrent.dim  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
dThermodynamicTemperature: Dim = DThermodynamicTemperature.dim  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
dAmountOfSubstance: Dim = DAmountOfSubstance.dim  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
dLuminousIntensity: Dim = DLuminousIntensity.dim  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)


class DimensionError(TypeError):  #95 (line in Coconut source)
    """What's wrong with an operation on quantities of different dimensions, which wouldn't type-check in Haskell."""  #96 (line in Coconut source)


class _coconut_union_DynamicDimension(_coconut.union_base):  #99 (line in Coconut source)
    """
    data DynamicDimension = NoDimension | SomeDimension Dimension' | AnyDimension
    -- AnyDimension is what 0 has
    """  #103 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoDimension], _coconut.typing.Type[SomeDimension], _coconut.typing.Type[AnyDimension]], ...]]'  #99 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DynamicDimension]]'  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        _coconut_union_variants = ('NoDimension', 'SomeDimension', 'AnyDimension')  #99 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DynamicDimension = _coconut.class_named(_coconut_py_str('DynamicDimension'))(_coconut_union_DynamicDimension)  #99 (line in Coconut source)
class NoDimension(_coconut_union_DynamicDimension, _coconut.collections.namedtuple("NoDimension", ()), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ()  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)

class SomeDimension(_coconut_union_DynamicDimension, _coconut.NamedTuple("SomeDimension", [("dimension", 'Dim')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('dimension',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        dimension: Dim  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dimension,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dimension',))  #105 (line in Coconut source)
class AnyDimension(_coconut_union_DynamicDimension, _coconut.collections.namedtuple("AnyDimension", ()), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ()  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)



if TYPE_CHECKING:  #99 (line in Coconut source)
    DynamicDimension = NoDimension | SomeDimension | AnyDimension  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _coconut_union_DynamicDimension.__union_variants__ = (NoDimension, SomeDimension, AnyDimension)  #99 (line in Coconut source)
    _coconut_union_DynamicDimension.__union__ = _coconut_union_DynamicDimension  #99 (line in Coconut source)
    DynamicDimension = _coconut_union_DynamicDimension  #99 (line in Coconut source)

if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def dynamicDimension(x: T.Any) -> DynamicDimension:  #109 (line in Coconut source)
        """
    dynamicDimension :: HasDynamicDimension a => a -> DynamicDimension
    -- of a quantity, a unit, a Dim, or the type of any of these
    """  #109 (line in Coconut source)

        _coconut_case_item_0 = x  #115 (line in Coconut source)
        if _coconut.bool():  #115 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #115 (line in Coconut source)
            return _coconut_case_x_0  #115 (line in Coconut source)
        if _coconut.isinstance(x, Dim):  #116 (line in Coconut source)
            _coconut_case_x_1 = x  #116 (line in Coconut source)
            return SomeDimension(_coconut_case_x_1)  #116 (line in Coconut source)
        _coconut_case_item_1 = x  #117 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #117 (line in Coconut source)
        if _coconut.bool():  #117 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #117 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #117 (line in Coconut source)
            if (issubclass)(_coconut_case_x_2, Dimension):  #117 (line in Coconut source)
                return SomeDimension(_coconut_case_x_2.dim)  #117 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #118 (line in Coconut source)
        if (hasattr)(_coconut_case_x_3, "__dynamicDimension__") and not (isinstance)(_coconut_case_x_3, type):  #119 (line in Coconut source)
            return _coconut_case_x_3.__dynamicDimension__()  #120 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #121 (line in Coconut source)
        return _of_type(unalias(_coconut_case_x_4))  #121 (line in Coconut source)


else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'DynamicDimension'})  #109 (line in Coconut source)
    def dynamicDimension(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    dynamicDimension :: HasDynamicDimension a => a -> DynamicDimension
    -- of a quantity, a unit, a Dim, or the type of any of these
    """  #109 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, (NoDimension, SomeDimension, AnyDimension)):  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)

                return x  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Dim):  #116 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)

                return SomeDimension(x)  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, type):  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)
                if (issubclass)(x, Dimension):  #117 (line in Coconut source)

                    return SomeDimension(x.dim)  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_0 = False  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
                if (hasattr)(x, "__dynamicDimension__") and not (isinstance)(x, type):  #119 (line in Coconut source)

                    return _coconut_tail_call_of(x.__dynamicDimension__)()  #120 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_0 = False  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)

                return _coconut_tail_call_of(_of_type)(unalias(x))  #121 (line in Coconut source)



        if _coconut_match_check_0 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dynamicDimension', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




@_coconut_tco  #124 (line in Coconut source)
def _of_type(tp: T.Any) -> DynamicDimension:  #124 (line in Coconut source)
    """The dimension in Quantity[DLength, float]."""  #125 (line in Coconut source)
    args = T.get_args(tp)  #126 (line in Coconut source)
    if not args:  #127 (line in Coconut source)
        raise TypeError(f"{tp!r} has no dimension")  #128 (line in Coconut source)
    if args[0] is T.Any:  #129 (line in Coconut source)
        return AnyDimension()  #129 (line in Coconut source)
    return _coconut_tail_call_of(dynamicDimension)(unalias(args[0]))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_type)  #124 (line in Coconut source)


def dimension(x: T.Any) -> Dim:  #132 (line in Coconut source)
    """
    dimension :: HasDimension a => a -> Dimension'
    """  #135 (line in Coconut source)
    _coconut_case_match_to_0 = dynamicDimension(x)  #136 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #137 (line in Coconut source)
        found = _coconut_sentinel  #137 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, SomeDimension):  #137 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is SomeDimension and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, SomeDimension, 'SomeDimension', 1)  #137 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #137 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_5[0]  #137 (line in Coconut source)
            _coconut_case_match_check_0 = True  #137 (line in Coconut source)
    if _coconut_case_match_check_0:  #137 (line in Coconut source)
        found = _coconut_match_set_name_found  #137 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
        return found  #138 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
        raise DimensionError(f"{x!r} doesn't have one dimension")  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimension)  #132 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    def matchDimensions(x: DynamicDimension, y: DynamicDimension) -> DynamicDimension:  #143 (line in Coconut source)
        """
    matchDimensions :: DynamicDimension -> DynamicDimension -> DynamicDimension
    -- the dimension that both have
    """  #143 (line in Coconut source)

        if _coconut.isinstance(x, AnyDimension):  #149 (line in Coconut source)
            return y  #149 (line in Coconut source)
        if _coconut.isinstance(y, AnyDimension):  #150 (line in Coconut source)
            return x  #150 (line in Coconut source)
        if x == y:  #151 (line in Coconut source)
            return x  #151 (line in Coconut source)
        return NoDimension()  #152 (line in Coconut source)


else:  #143 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'DynamicDimension', "y": 'DynamicDimension', "return": 'DynamicDimension'})  #143 (line in Coconut source)
    def matchDimensions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """
    matchDimensions :: DynamicDimension -> DynamicDimension -> DynamicDimension
    -- the dimension that both have
    """  #143 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #143 (line in Coconut source)
        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, AnyDimension):  #149 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is AnyDimension and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, AnyDimension, 'AnyDimension', 0)  #149 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_7  #149 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                y = _coconut_match_set_name_y  #149 (line in Coconut source)

                return y  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, AnyDimension):  #150 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is AnyDimension and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, AnyDimension, 'AnyDimension', 0)  #150 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                x = _coconut_match_set_name_x  #150 (line in Coconut source)

                return x  #150 (line in Coconut source)

        if not _coconut_match_check_1:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #151 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #151 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_12  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)
                x = _coconut_match_set_name_x  #151 (line in Coconut source)
                y = _coconut_match_set_name_y  #151 (line in Coconut source)
                if x == y:  #151 (line in Coconut source)

                    return x  #151 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut_match_check_1 = False  #151 (line in Coconut source)

        if not _coconut_match_check_1:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2:  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)

                return NoDimension()  #152 (line in Coconut source)



        if _coconut_match_check_1 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def matchDimensions', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




def isCompatibleWith(x: T.Any, dim: Dim) -> bool:  #155 (line in Coconut source)
    """
    isCompatibleWith :: HasDynamicDimension a => a -> Dimension' -> Bool
    """  #158 (line in Coconut source)
    return dynamicDimension(x) in (AnyDimension(), SomeDimension(dim))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCompatibleWith)  #155 (line in Coconut source)


def hasSomeDimension(x: T.Any) -> bool:  #162 (line in Coconut source)
    """
    hasSomeDimension :: HasDynamicDimension a => a -> Bool
    """  #165 (line in Coconut source)
    return dynamicDimension(x) != NoDimension()  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasSomeDimension)  #162 (line in Coconut source)


def recip(dim: Dim) -> Dim:  #169 (line in Coconut source)
    """
    recip :: Dimension' -> Dimension'
    """  #172 (line in Coconut source)
    return dim**-1  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recip)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def nroot(n: int, dim: Dim) -> Maybe[Dim]:  #176 (line in Coconut source)
    """
    nroot :: Int -> Dimension' -> Maybe Dimension'
    """  #179 (line in Coconut source)
    if n:  #180 (line in Coconut source)
        return _coconut_tail_call_of(fractionalPower)(dim, _Fraction(1, n))  #180 (line in Coconut source)
    return nothing  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nroot)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def sqrt(dim: Dim) -> Maybe[Dim]:  #183 (line in Coconut source)
    """
    sqrt :: Dimension' -> Maybe Dimension'
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(nroot)(2, dim)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqrt)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def cbrt(dim: Dim) -> Maybe[Dim]:  #190 (line in Coconut source)
    """
    cbrt :: Dimension' -> Maybe Dimension'
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(nroot)(3, dim)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbrt)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def fractionalPower(dim: Dim, n: T.Any) -> Maybe[Dim]:  #197 (line in Coconut source)
    """dim ** n, for any number n, if its powers are whole numbers."""  #198 (line in Coconut source)
    powers = [power * n for power in dim]  #199 (line in Coconut source)
    whole = [round(power) for power in powers]  #200 (line in Coconut source)
    if all((abs(power - near) < 1e-9 for power, near in zip(powers, whole))):  #203 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Dim(*whole))  #202 (line in Coconut source)
    return nothing  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fractionalPower)  #197 (line in Coconut source)


def asList(dim: Dim) -> _coconut.typing.Sequence[int]:  #208 (line in Coconut source)
    """
    asList :: Dimension' -> [Int]
    """  #211 (line in Coconut source)
    return [*dim,]  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asList)  #208 (line in Coconut source)


__all__ = [  #215 (line in Coconut source)
    "Dim",  #216 (line in Coconut source)
    "Dimension",  #217 (line in Coconut source)
    "DOne",  #218 (line in Coconut source)
    "DLength",  #219 (line in Coconut source)
    "DMass",  #220 (line in Coconut source)
    "DTime",  #221 (line in Coconut source)
    "DElectricCurrent",  #222 (line in Coconut source)
    "DThermodynamicTemperature",  #223 (line in Coconut source)
    "DAmountOfSubstance",  #224 (line in Coconut source)
    "DLuminousIntensity",  #225 (line in Coconut source)
    "dOne",  #226 (line in Coconut source)
    "dLength",  #227 (line in Coconut source)
    "dMass",  #228 (line in Coconut source)
    "dTime",  #229 (line in Coconut source)
    "dElectricCurrent",  #230 (line in Coconut source)
    "dThermodynamicTemperature",  #231 (line in Coconut source)
    "dAmountOfSubstance",  #232 (line in Coconut source)
    "dLuminousIntensity",  #233 (line in Coconut source)
    "DimensionError",  #234 (line in Coconut source)
    "DynamicDimension",  #235 (line in Coconut source)
    "NoDimension",  #236 (line in Coconut source)
    "SomeDimension",  #237 (line in Coconut source)
    "AnyDimension",  #238 (line in Coconut source)
    "dynamicDimension",  #239 (line in Coconut source)
    "dimension",  #240 (line in Coconut source)
    "matchDimensions",  #241 (line in Coconut source)
    "isCompatibleWith",  #242 (line in Coconut source)
    "hasSomeDimension",  #243 (line in Coconut source)
    "recip",  #244 (line in Coconut source)
    "nroot",  #245 (line in Coconut source)
    "sqrt",  #246 (line in Coconut source)
    "cbrt",  #247 (line in Coconut source)
    "fractionalPower",  #248 (line in Coconut source)
    "asList"]  #249 (line in Coconut source)
