#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3f85819e

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Moduli/Multiplicative.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Moduli.Multiplicative (from arithmoi): the residues that have an inverse, which
are a group, and the numbers whose powers are all of it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



from math import gcd as _gcd  #6 (line in Coconut source)
from math import isqrt as _isqrt  #6 (line in Coconut source)

from prelude.Data.Mod import Mod  #8 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Singleton import CG2  #9 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Singleton import CG4  #9 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Singleton import CGDoubleOddPrimePower  #9 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Singleton import CGOddPrimePower  #9 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Singleton import CyclicGroup  #9 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import factor_int  #16 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #17 (line in Coconut source)
from prelude.base.deriving import deriving  #18 (line in Coconut source)
from prelude.base.deriving import Ord  #18 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)


@deriving(Ord)  #22 (line in Coconut source)
class MultMod(_coconut.typing.NamedTuple("MultMod", [("multElement", 'Mod')])):  #23 (line in Coconut source)
    """
    newtype MultMod m = MultMod { multElement :: Mod m }
    -- a residue that has an inverse: a Monoid, which multiplies them, and a Group
    """  #27 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('multElement',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        multElement: Mod  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (multElement,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    @_coconut_tco  #28 (line in Coconut source)
    def __mappend__(self, other: MultMod) -> MultMod:  #28 (line in Coconut source)
        return _coconut_tail_call_of(MultMod)(  #28 (line in Coconut source)
            self.multElement * other.multElement)  #29 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __mempty__(self) -> MultMod:  #32 (line in Coconut source)
        return _coconut_tail_call_of(MultMod)(Mod(1, self.multElement.modulus))  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __stimes__(self, n: int) -> MultMod:  #34 (line in Coconut source)
        return _coconut_tail_call_of(MultMod)(self.multElement**n)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __invert__(self) -> MultMod:  #36 (line in Coconut source)
        return _coconut_tail_call_of(invertGroup)(self)  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __minBound__(self) -> MultMod:  #38 (line in Coconut source)
        return _coconut_tail_call_of(MultMod)(Mod(1, self.multElement.modulus))  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __maxBound__(self) -> MultMod:  #40 (line in Coconut source)
        return _coconut_tail_call_of(MultMod)(Mod(-1, self.multElement.modulus))  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('multElement',))  #40 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def isMultElement(x: Mod) -> Maybe[MultMod]:  #43 (line in Coconut source)
    """
    isMultElement :: KnownNat m => Mod m -> Maybe (MultMod m)
    -- if it has an inverse
    """  #47 (line in Coconut source)
    if _gcd(x.unMod, x.modulus) == 1:  #48 (line in Coconut source)
        return _coconut_tail_call_of(Just)(MultMod(x))  #48 (line in Coconut source)
    return nothing  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isMultElement)  #43 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def invertGroup(x: MultMod) -> MultMod:  #51 (line in Coconut source)
    """
    invertGroup :: KnownNat m => MultMod m -> MultMod m
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(MultMod)(1 / x.multElement)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invertGroup)  #51 (line in Coconut source)


@deriving(Ord)  #58 (line in Coconut source)
class PrimitiveRoot(_coconut.typing.NamedTuple("PrimitiveRoot", [("unPrimitiveRoot", 'MultMod')])):  #59 (line in Coconut source)
    """
    newtype PrimitiveRoot m = PrimitiveRoot { unPrimitiveRoot :: MultMod m }
    -- a residue whose powers are all of the ones that have an inverse
    """  #63 (line in Coconut source)


    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('unPrimitiveRoot',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        unPrimitiveRoot: MultMod  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPrimitiveRoot,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPrimitiveRoot',))  #59 (line in Coconut source)

def generates(p: int, k: int, g: int) -> bool:  #66 (line in Coconut source)
    """Whether the powers of g are all of the residues that p doesn't divide, by the modulus p ** k."""  #67 (line in Coconut source)
    return (  #68 (line in Coconut source)
        g % p != 0  #69 (line in Coconut source)
        and all((pow(g, (p - 1) // q, p) != 1 for q, _ in factor_int(p - 1)))  #70 (line in Coconut source)
        and (k == 1 or pow(g, p - 1, p * p) != 1))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generates)  #66 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def is_generator(group: CyclicGroup, r: int) -> bool:  #75 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #75 (line in Coconut source)
            if _coconut.isinstance(group, _coconut.unhandled_data_type(CG2, 0)[0] or CG2) or _coconut.isinstance(group, _coconut.unhandled_data_type(CG4, 0)[0] or CG4) or _coconut.isinstance(group, _coconut.unhandled_data_type(CGOddPrimePower, 2)[0] or CGOddPrimePower) and _coconut.isinstance(group, _coconut.unhandled_data_type(CGDoubleOddPrimePower, 2)[0] or CGDoubleOddPrimePower):  #75 (line in Coconut source)
                pass  #75 (line in Coconut source)
            elif _coconut.isinstance(group, _coconut.unhandled_data_type(CGOddPrimePower, 2)[0] or CGOddPrimePower):  #75 (line in Coconut source)
                _coconut.match_unhandled(group)  #75 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(CGOddPrimePower)(group)[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Prime, 1)[0] or Prime):  #75 (line in Coconut source)
                    pass  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #75 (line in Coconut source)
            elif _coconut.isinstance(group, _coconut.unhandled_data_type(CGDoubleOddPrimePower, 2)[0] or CGDoubleOddPrimePower):  #75 (line in Coconut source)
                _coconut.match_unhandled(group)  #75 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.fields_of(CGDoubleOddPrimePower)(group)[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Prime, 1)[0] or Prime):  #75 (line in Coconut source)
                    pass  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #75 (line in Coconut source)
            else:  #75 (line in Coconut source)
                _coconut.match_must_be_total(group)  #75 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, CG2, 'CG2', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, CG4, 'CG4', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, CGOddPrimePower, 'CGOddPrimePower', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(CG2, _coconut.typing.cast(CG2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        if _coconut.is_instance(group, _coconut_case_instance_0):  #77 (line in Coconut source)
            return r % 2 == 1  #77 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CG4, _coconut.typing.cast(CG4, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #78 (line in Coconut source)
        if _coconut.is_instance(group, _coconut_case_instance_1):  #78 (line in Coconut source)
            return r % 4 == 3  #78 (line in Coconut source)
        if _coconut.isinstance(group, CGOddPrimePower) and _coconut.bool():  #79 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(CGOddPrimePower)(group)[0]  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Prime)  #79 (line in Coconut source)
            _coconut_case_p_0 = _coconut.fields_of(Prime)(_coconut_case_item_0)[0]  #79 (line in Coconut source)
            _coconut_case_k_0 = _coconut.fields_of(CGOddPrimePower)(group)[1]  #79 (line in Coconut source)
            return generates(_coconut_case_p_0, _coconut_case_k_0, r)  #79 (line in Coconut source)
        if _coconut.isinstance(group, CGDoubleOddPrimePower) and _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(CGDoubleOddPrimePower)(group)[0]  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Prime)  #80 (line in Coconut source)
            _coconut_case_p_1 = _coconut.fields_of(Prime)(_coconut_case_item_1)[0]  #80 (line in Coconut source)
            _coconut_case_k_1 = _coconut.fields_of(CGDoubleOddPrimePower)(group)[1]  #80 (line in Coconut source)
            return r % 2 == 1 and generates(_coconut_case_p_1, _coconut_case_k_1, r)  #80 (line in Coconut source)


        raise _coconut.NotImplementedError  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('1 group, r', {"group": 'CyclicGroup', "r": 'int', "return": 'bool'})  #75 (line in Coconut source)
    def is_generator(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CG2):  #77 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, CG2, 'CG2', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_1  #77 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                r = _coconut_match_set_name_r  #77 (line in Coconut source)

                return r % 2 == 1  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, CG4):  #78 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, CG4, 'CG4', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_4  #78 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                r = _coconut_match_set_name_r  #78 (line in Coconut source)

                return r % 4 == 3  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, CGOddPrimePower):  #79 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, CGOddPrimePower, 'CGOddPrimePower', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_7  #79 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #79 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #79 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_8[1]  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, Prime):  #79 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #79 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_10[0]  #79 (line in Coconut source)
                                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                    _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                p = _coconut_match_set_name_p  #79 (line in Coconut source)
                k = _coconut_match_set_name_k  #79 (line in Coconut source)
                r = _coconut_match_set_name_r  #79 (line in Coconut source)

                return _coconut_tail_call_of(generates)(p, k, r)  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, CGDoubleOddPrimePower):  #80 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_12  #80 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #80 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_13[1]  #80 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Prime):  #80 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #80 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_15[0]  #80 (line in Coconut source)
                                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                    _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                p = _coconut_match_set_name_p  #80 (line in Coconut source)
                k = _coconut_match_set_name_k  #80 (line in Coconut source)
                r = _coconut_match_set_name_r  #80 (line in Coconut source)

                if TYPE_CHECKING:  #80 (line in Coconut source)
                    return r % 2 == 1 and generates(p, k, r)  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut_tail_operand_0 = r % 2 == 1  #80 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #80 (line in Coconut source)
                        return _coconut_tail_operand_0  #80 (line in Coconut source)
                    return _coconut_tail_call_of(generates)(p, k, r)  #80 (line in Coconut source)




        if _coconut_match_check_0 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def is_generator', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)




@_coconut_tco  #83 (line in Coconut source)
def isPrimitiveRoot(group: CyclicGroup, x: Mod) -> Maybe[PrimitiveRoot]:  #83 (line in Coconut source)
    """
    isPrimitiveRoot :: (Integral a, UniqueFactorisation a) => CyclicGroup a m -> Mod m -> Maybe (PrimitiveRoot m)
    -- for the cyclic group of x's modulus (from Moduli.Singleton)
    """  #87 (line in Coconut source)
    if is_generator(group, x.unMod):  #88 (line in Coconut source)
        return _coconut_tail_call_of(Just)(PrimitiveRoot(MultMod(x)))  #88 (line in Coconut source)
    return nothing  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrimitiveRoot)  #83 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def discreteLogarithm(group: CyclicGroup, root: PrimitiveRoot, x: MultMod) -> int:  #91 (line in Coconut source)
        """
    discreteLogarithm :: CyclicGroup Integer m -> PrimitiveRoot m -> MultMod m -> Natural
    -- the n with root ** n == x, in about O(sqrt(p)) for the largest prime p whose power is the
    --  modulus
    """  #91 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #91 (line in Coconut source)
            if _coconut.isinstance(group, _coconut.unhandled_data_type(CG2, 0)[0] or CG2) or _coconut.isinstance(group, _coconut.unhandled_data_type(CG4, 0)[0] or CG4) or _coconut.isinstance(group, _coconut.unhandled_data_type(CGOddPrimePower, 2)[0] or CGOddPrimePower) and _coconut.isinstance(group, _coconut.unhandled_data_type(CGDoubleOddPrimePower, 2)[0] or CGDoubleOddPrimePower):  #91 (line in Coconut source)
                pass  #91 (line in Coconut source)
            elif _coconut.isinstance(group, _coconut.unhandled_data_type(CGOddPrimePower, 2)[0] or CGOddPrimePower):  #91 (line in Coconut source)
                _coconut.match_unhandled(group)  #91 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.fields_of(CGOddPrimePower)(group)[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Prime, 1)[0] or Prime):  #91 (line in Coconut source)
                    pass  #91 (line in Coconut source)
                else:  #91 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #91 (line in Coconut source)
            elif _coconut.isinstance(group, _coconut.unhandled_data_type(CGDoubleOddPrimePower, 2)[0] or CGDoubleOddPrimePower):  #91 (line in Coconut source)
                _coconut.match_unhandled(group)  #91 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.fields_of(CGDoubleOddPrimePower)(group)[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Prime, 1)[0] or Prime):  #91 (line in Coconut source)
                    pass  #91 (line in Coconut source)
                else:  #91 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #91 (line in Coconut source)
            else:  #91 (line in Coconut source)
                _coconut.match_must_be_total(group)  #91 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, CG2, 'CG2', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, CG4, 'CG4', 0)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, CGOddPrimePower, 'CGOddPrimePower', 2)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(CG2, _coconut.typing.cast(CG2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #98 (line in Coconut source)
        if _coconut.is_instance(group, _coconut_case_instance_2):  #98 (line in Coconut source)
            return 0  #98 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(CG4, _coconut.typing.cast(CG4, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #99 (line in Coconut source)
        if _coconut.is_instance(group, _coconut_case_instance_3):  #99 (line in Coconut source)
            return x.multElement.unMod // 2  #99 (line in Coconut source)
        if _coconut.isinstance(group, CGOddPrimePower) and _coconut.bool():  #100 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(CGOddPrimePower)(group)[0]  #100 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Prime)  #100 (line in Coconut source)
            _coconut_case_p_2 = _coconut.fields_of(Prime)(_coconut_case_item_2)[0]  #100 (line in Coconut source)
            _coconut_case_k_2 = _coconut.fields_of(CGOddPrimePower)(group)[1]  #100 (line in Coconut source)
            return _logarithm(_coconut_case_p_2, _coconut_case_k_2, root, x)  #100 (line in Coconut source)
        if _coconut.isinstance(group, CGDoubleOddPrimePower) and _coconut.bool():  #101 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(CGDoubleOddPrimePower)(group)[0]  #101 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Prime)  #101 (line in Coconut source)
            _coconut_case_p_3 = _coconut.fields_of(Prime)(_coconut_case_item_3)[0]  #101 (line in Coconut source)
            _coconut_case_k_3 = _coconut.fields_of(CGDoubleOddPrimePower)(group)[1]  #101 (line in Coconut source)
            return _logarithm(_coconut_case_p_3, _coconut_case_k_3, root, x)  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('1 group, root, x', {"group": 'CyclicGroup', "root": 'PrimitiveRoot', "x": 'MultMod', "return": 'int'})  #91 (line in Coconut source)
    def discreteLogarithm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """
    discreteLogarithm :: CyclicGroup Integer m -> PrimitiveRoot m -> MultMod m -> Natural
    -- the n with root ** n == x, in about O(sqrt(p)) for the largest prime p whose power is the
    --  modulus
    """  #91 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #91 (line in Coconut source)
        if not _coconut_match_check_1:  #98 (line in Coconut source)
            if _coconut_match_args_len == 3:  #98 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, CG2):  #98 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, CG2, 'CG2', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)

                return 0  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, CG4):  #99 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, CG4, 'CG4', 0)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19  #99 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)

                return x.multElement.unMod // 2  #99 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("root" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("root")  #100 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, CGOddPrimePower):  #100 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_21, CGOddPrimePower, 'CGOddPrimePower', 2)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    _coconut_match_set_name_root = _coconut_match_temp_22  #100 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #100 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #100 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_24[1]  #100 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_25, Prime):  #100 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #100 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_26[0]  #100 (line in Coconut source)
                                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                    _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                p = _coconut_match_set_name_p  #100 (line in Coconut source)
                k = _coconut_match_set_name_k  #100 (line in Coconut source)
                root = _coconut_match_set_name_root  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)

                return _coconut_tail_call_of(_logarithm)(p, k, root, x)  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("root" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("root")  #101 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, CGDoubleOddPrimePower):  #101 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_27, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    _coconut_match_set_name_root = _coconut_match_temp_28  #101 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #101 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #101 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30[0]  #101 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_30[1]  #101 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_31, Prime):  #101 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                            if _coconut_match_temp_32 is not None:  #101 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_32[0]  #101 (line in Coconut source)
                                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                    _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                p = _coconut_match_set_name_p  #101 (line in Coconut source)
                k = _coconut_match_set_name_k  #101 (line in Coconut source)
                root = _coconut_match_set_name_root  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)

                return _coconut_tail_call_of(_logarithm)(p, k, root, x)  #101 (line in Coconut source)



        if _coconut_match_check_1 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def discreteLogarithm', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




@_coconut_tco  #104 (line in Coconut source)
def _logarithm(  #104 (line in Coconut source)
    p: int,  #105 (line in Coconut source)
    k: int,  #106 (line in Coconut source)
    root: PrimitiveRoot,  #107 (line in Coconut source)
    x: MultMod  #108 (line in Coconut source)
    ) -> int:  #109 (line in Coconut source)
    return _coconut_tail_call_of(discrete_logarithm)(  #109 (line in Coconut source)
        p, k, root.unPrimitiveRoot.multElement.unMod, x.multElement.unMod)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logarithm)  #104 (line in Coconut source)


def discrete_logarithm(p: int, k: int, a: int, b: int) -> int:  #114 (line in Coconut source)
    """The n with a ** n == b by the modulus p ** k, by Bach's method if k > 1."""  #115 (line in Coconut source)
    from prelude.Math.NumberTheory.Moduli.Chinese import chinese  #116 (line in Coconut source)

    base = _discrete_logarithm(p, a % p, b % p)  #118 (line in Coconut source)
    if k == 1:  #119 (line in Coconut source)
        return base  #120 (line in Coconut source)
    m = p**(k - 1)  #121 (line in Coconut source)
    part = _theta(p, m, b) * pow(_theta(p, m, a), -1, m) % m  #122 (line in Coconut source)
    _coconut_case_match_to_0 = chinese((base, p - 1), (part, m))  #123 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
    if TYPE_CHECKING:  #124 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #124 (line in Coconut source)
        _coconut_match_set_name_order = _coconut_sentinel  #124 (line in Coconut source)
        n = _coconut_sentinel  #124 (line in Coconut source)
        order = _coconut_sentinel  #124 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #124 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #124 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_temp_33[0]  #124 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #124 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_34[0]  #124 (line in Coconut source)
                _coconut_match_set_name_order = _coconut_match_temp_34[1]  #124 (line in Coconut source)
                _coconut_case_match_check_0 = True  #124 (line in Coconut source)
    if _coconut_case_match_check_0:  #124 (line in Coconut source)
        n = _coconut_match_set_name_n  #124 (line in Coconut source)
        order = _coconut_match_set_name_order  #124 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #124 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((n, order)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
        return n % order  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
        error("discreteLogarithm: the logarithms don't fit together")  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discrete_logarithm)  #114 (line in Coconut source)


def _theta(p: int, m: int, a: int) -> int:  #130 (line in Coconut source)
    return (pow(a, m * (p - 1), m * m * p) - 1) // (m * p) % m  #131 (line in Coconut source)


#: up to this, a table of the baby steps is small enough
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_theta)  #130 (line in Coconut source)


_TABLE_LIMIT = 10**12  #135 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _discrete_logarithm(p: int, a: int, b: int) -> int:  #138 (line in Coconut source)
    if p < _TABLE_LIMIT:  #139 (line in Coconut source)
        return _coconut_tail_call_of(_baby_steps)(p, a, b)  #139 (line in Coconut source)
    return _coconut_tail_call_of(_pollard)(p, a, b)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discrete_logarithm)  #138 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _baby_steps(p: int, a: int, b: int) -> int:  #142 (line in Coconut source)
    """Shanks's baby steps and giant steps: n as i * m + j."""  #143 (line in Coconut source)
    m = _isqrt(max(p - 2, 0)) + 1  #144 (line in Coconut source)
    babies = {x: j for j, x in enumerate(_coconut_iter_getitem(iterate(lambda x: x * a % p, 1 % p), _coconut.slice(None, m)))}  #145 (line in Coconut source)
    giant = pow(a, -m, p)  #146 (line in Coconut source)
    found = (  #147 (line in Coconut source)
        i * m + babies[x]  #148 (line in Coconut source)
        for i, x in enumerate(_coconut_iter_getitem(iterate(lambda x: x * giant % p, b), _coconut.slice(None, m)))  #149 (line in Coconut source)
        if x in babies)  #150 (line in Coconut source)
    n = next(found, None)  #152 (line in Coconut source)
    if n is not None:  #153 (line in Coconut source)
        return n  #153 (line in Coconut source)
    return _coconut_tail_call_of(error)("discreteLogarithm: not a primitive root")  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_baby_steps)  #142 (line in Coconut source)


def _pollard(p: int, a: int, b: int) -> int:  #156 (line in Coconut source)
    """
    Pollard's rho: a walk through a ** i * b ** j that looks random, until it meets itself, which
    gives an equation for the logarithm.
    """  #160 (line in Coconut source)
    from prelude.Math.NumberTheory.Moduli.Equations import solve_linear  #161 (line in Coconut source)

    n = p - 1  #163 (line in Coconut source)

    def step(state: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #165 (line in Coconut source)
        x, i, j = state  #166 (line in Coconut source)
        _coconut_case_match_to_1 = x % 3  #167 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #168 (line in Coconut source)
        if _coconut_case_match_to_1 == 0:  #168 (line in Coconut source)
            _coconut_case_match_check_1 = True  #168 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #168 (line in Coconut source)
            return (x * x % p, 2 * i % n, 2 * j % n)  #169 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #170 (line in Coconut source)
            if _coconut_case_match_to_1 == 1:  #170 (line in Coconut source)
                _coconut_case_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #170 (line in Coconut source)
                return (a * x % p, (i + 1) % n, j)  #171 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #172 (line in Coconut source)
            return (b * x % p, i, (j + 1) % n)  #173 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #165 (line in Coconut source)


    @_coconut_tco  #175 (line in Coconut source)
    def solutions(start: _coconut.typing.Sequence[int]) -> _coconut.typing.Iterable[int]:  #175 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((step(t), step(step(h)))) for [t, h] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #179 (line in Coconut source)
        else:  #176 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #176 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #176 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_sentinel  #176 (line in Coconut source)
                    t = _coconut_sentinel  #176 (line in Coconut source)
                    h = _coconut_sentinel  #176 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((t, h))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #176 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2)):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((t, h))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_35[0]  #176 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_35[1]  #176 (line in Coconut source)
                if _coconut_match_kwargs:  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((t, h))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                t = _coconut_match_set_name_t  #176 (line in Coconut source)
                h = _coconut_match_set_name_h  #176 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((t, h))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
                return (step(t), step(step(h)))  #179 (line in Coconut source)

        tortoise, hare = next(  #176 (line in Coconut source)
            ((t, h)  #177 (line in Coconut source)
            for t, h in iterate(  #178 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([((step(t), step(step(h)))) for [t, h] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #179 (line in Coconut source)
                (step(start), step(step(start))))  #180 (line in Coconut source)
            if t[0] == h[0]))  #182 (line in Coconut source)
        _, i1, j1 = tortoise  #184 (line in Coconut source)
        _, i2, j2 = hare  #185 (line in Coconut source)
        if _gcd(j1 - j2, n) < _isqrt(n):  #187 (line in Coconut source)
            return _coconut_tail_call_of(solve_linear)(n, j1 - j2, i1 - i2)  #187 (line in Coconut source)
        return []  #187 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(solutions, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #175 (line in Coconut source)


    starts = (  #190 (line in Coconut source)
        (pow(a, i, p) * pow(b, j, p) % p, i, j) for i in count() for j in range(i + 1))  #191 (line in Coconut source)
    return next((x for start in starts for x in solutions(start) if pow(a, x, p) == b))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pollard)  #156 (line in Coconut source)


__all__ = [  #196 (line in Coconut source)
    "MultMod",  #197 (line in Coconut source)
    "isMultElement",  #198 (line in Coconut source)
    "invertGroup",  #199 (line in Coconut source)
    "PrimitiveRoot",  #200 (line in Coconut source)
    "isPrimitiveRoot",  #201 (line in Coconut source)
    "discreteLogarithm"]  #202 (line in Coconut source)
