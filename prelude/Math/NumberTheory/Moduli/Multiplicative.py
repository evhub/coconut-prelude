#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7035a77b

# Compiled with Coconut version 3.4.0-post_dev142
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
class MultMod(_coconut.NamedTuple("MultMod", [("multElement", 'Mod')])):  #23 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        multElement: Mod  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (multElement,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    @_coconut_tco  #29 (line in Coconut source)
    def __mappend__(self, other: MultMod) -> MultMod:  #29 (line in Coconut source)
        return _coconut_tail_call_of(MultMod)(  #29 (line in Coconut source)
            self.multElement * other.multElement)  #30 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __mempty__(self) -> MultMod:  #33 (line in Coconut source)
        return _coconut_tail_call_of(MultMod)(Mod(1, self.multElement.modulus))  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __stimes__(self, n: int) -> MultMod:  #35 (line in Coconut source)
        return _coconut_tail_call_of(MultMod)(self.multElement**n)  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __invert__(self) -> MultMod:  #37 (line in Coconut source)
        return _coconut_tail_call_of(invertGroup)(self)  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __minBound__(self) -> MultMod:  #39 (line in Coconut source)
        return _coconut_tail_call_of(MultMod)(Mod(1, self.multElement.modulus))  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __maxBound__(self) -> MultMod:  #41 (line in Coconut source)
        return _coconut_tail_call_of(MultMod)(Mod(-1, self.multElement.modulus))  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('multElement',))  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def isMultElement(x: Mod) -> Maybe[MultMod]:  #44 (line in Coconut source)
    """
    isMultElement :: KnownNat m => Mod m -> Maybe (MultMod m)
    -- if it has an inverse
    """  #48 (line in Coconut source)
    if _gcd(x.unMod, x.modulus) == 1:  #49 (line in Coconut source)
        return _coconut_tail_call_of(Just)(MultMod(x))  #49 (line in Coconut source)
    return nothing  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isMultElement)  #44 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def invertGroup(x: MultMod) -> MultMod:  #52 (line in Coconut source)
    """
    invertGroup :: KnownNat m => MultMod m -> MultMod m
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(MultMod)(1 / x.multElement)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invertGroup)  #52 (line in Coconut source)


@deriving(Ord)  #59 (line in Coconut source)
class PrimitiveRoot(_coconut.NamedTuple("PrimitiveRoot", [("unPrimitiveRoot", 'MultMod')])):  #60 (line in Coconut source)
    """
    newtype PrimitiveRoot m = PrimitiveRoot { unPrimitiveRoot :: MultMod m }
    -- a residue whose powers are all of the ones that have an inverse
    """  #64 (line in Coconut source)


    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('unPrimitiveRoot',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        unPrimitiveRoot: MultMod  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPrimitiveRoot,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPrimitiveRoot',))  #60 (line in Coconut source)

def generates(p: int, k: int, g: int) -> bool:  #67 (line in Coconut source)
    """Whether the powers of g are all of the residues that p doesn't divide, by the modulus p ** k."""  #68 (line in Coconut source)
    return (  #69 (line in Coconut source)
        g % p != 0  #70 (line in Coconut source)
        and all((pow(g, (p - 1) // q, p) != 1 for q, _ in factor_int(p - 1)))  #71 (line in Coconut source)
        and (k == 1 or pow(g, p - 1, p * p) != 1))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generates)  #67 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def is_generator(group: CyclicGroup, r: int) -> bool:  #76 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #76 (line in Coconut source)
            if _coconut.isinstance(group, _coconut.unhandled_data_type(CG2, 0)[0] or CG2) or _coconut.isinstance(group, _coconut.unhandled_data_type(CG4, 0)[0] or CG4) or _coconut.isinstance(group, _coconut.unhandled_data_type(CGOddPrimePower, 2)[0] or CGOddPrimePower) and _coconut.isinstance(group, _coconut.unhandled_data_type(CGDoubleOddPrimePower, 2)[0] or CGDoubleOddPrimePower):  #76 (line in Coconut source)
                pass  #76 (line in Coconut source)
            elif _coconut.isinstance(group, _coconut.unhandled_data_type(CGOddPrimePower, 2)[0] or CGOddPrimePower):  #76 (line in Coconut source)
                _coconut.match_unhandled(group)  #76 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(CGOddPrimePower)(group))[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Prime, 1)[0] or Prime):  #76 (line in Coconut source)
                    pass  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #76 (line in Coconut source)
            elif _coconut.isinstance(group, _coconut.unhandled_data_type(CGDoubleOddPrimePower, 2)[0] or CGDoubleOddPrimePower):  #76 (line in Coconut source)
                _coconut.match_unhandled(group)  #76 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(CGDoubleOddPrimePower)(group))[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Prime, 1)[0] or Prime):  #76 (line in Coconut source)
                    pass  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(group)  #76 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, CG2, 'CG2', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, CG4, 'CG4', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, CGOddPrimePower, 'CGOddPrimePower', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(CG2, _coconut.typing.cast(CG2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #78 (line in Coconut source)
        if _coconut.is_instance(group, _coconut_case_instance_0):  #78 (line in Coconut source)
            return r % 2 == 1  #78 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CG4, _coconut.typing.cast(CG4, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        if _coconut.is_instance(group, _coconut_case_instance_1):  #79 (line in Coconut source)
            return r % 4 == 3  #79 (line in Coconut source)
        if _coconut.isinstance(group, CGOddPrimePower) and _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(CGOddPrimePower)(group))[0]  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Prime)  #80 (line in Coconut source)
            _coconut_case_p_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(_coconut_case_item_0))[0]  #80 (line in Coconut source)
            _coconut_case_k_0 = _coconut.data_fields_tuple(_coconut.fields_of(CGOddPrimePower)(group))[1]  #80 (line in Coconut source)
            return generates(_coconut_case_p_0, _coconut_case_k_0, r)  #80 (line in Coconut source)
        if _coconut.isinstance(group, CGDoubleOddPrimePower) and _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(CGDoubleOddPrimePower)(group))[0]  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Prime)  #81 (line in Coconut source)
            _coconut_case_p_1 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(_coconut_case_item_1))[0]  #81 (line in Coconut source)
            _coconut_case_k_1 = _coconut.data_fields_tuple(_coconut.fields_of(CGDoubleOddPrimePower)(group))[1]  #81 (line in Coconut source)
            return r % 2 == 1 and generates(_coconut_case_p_1, _coconut_case_k_1, r)  #81 (line in Coconut source)


        raise _coconut.NotImplementedError  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('1 group, r', {"group": 'CyclicGroup', "r": 'int', "return": 'bool'})  #76 (line in Coconut source)
    def is_generator(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
        if not TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #76 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, CG2 if TYPE_CHECKING or _coconut_type(CG2) is _coconut_type else _coconut_checkable(CG2)):  #78 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, CG2, 'CG2', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_2  #78 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #78 (line in Coconut source)
                        _coconut_match_check_0 = None  #78 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, CG2, 'CG2', 0, ())  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                r = _coconut_match_set_name_r  #78 (line in Coconut source)

                return r % 2 == 1  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, CG4 if TYPE_CHECKING or _coconut_type(CG4) is _coconut_type else _coconut_checkable(CG4)):  #79 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, CG4, 'CG4', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_5  #79 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #79 (line in Coconut source)
                        _coconut_match_check_0 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, CG4, 'CG4', 0, ())  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                r = _coconut_match_set_name_r  #79 (line in Coconut source)

                return r % 4 == 3  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, CGOddPrimePower if TYPE_CHECKING or _coconut_type(CGOddPrimePower) is _coconut_type else _coconut_checkable(CGOddPrimePower)):  #80 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, CGOddPrimePower, 'CGOddPrimePower', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_8  #80 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #80 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_9[1]  #80 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime)):  #80 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_10, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                            if _coconut_match_temp_0 is not None:  #80 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_0[0]  #80 (line in Coconut source)
                                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                    _coconut_match_check_0 = True  #80 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #80 (line in Coconut source)
                                _coconut_match_check_0 = None  #80 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_10, Prime, 'Prime', 1, ())  #80 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #80 (line in Coconut source)
                        _coconut_match_check_0 = None  #80 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, CGOddPrimePower, 'CGOddPrimePower', 2, ())  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                p = _coconut_match_set_name_p  #80 (line in Coconut source)
                k = _coconut_match_set_name_k  #80 (line in Coconut source)
                r = _coconut_match_set_name_r  #80 (line in Coconut source)

                return _coconut_tail_call_of(generates)(p, k, r)  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("r" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("r")  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, CGDoubleOddPrimePower if TYPE_CHECKING or _coconut_type(CGDoubleOddPrimePower) is _coconut_type else _coconut_checkable(CGDoubleOddPrimePower)):  #81 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_12  #81 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #81 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #81 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_13[1]  #81 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_14 or _coconut.isinstance(_coconut_match_temp_14, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))):  #81 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Prime, 'Prime', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_14 else _coconut_match_temp_14  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #81 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_15[0]  #81 (line in Coconut source)
                                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                    _coconut_match_check_0 = True  #81 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #81 (line in Coconut source)
                                _coconut_match_check_0 = None  #81 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_14, Prime, 'Prime', 1, ())  #81 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #81 (line in Coconut source)
                        _coconut_match_check_0 = None  #81 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2, ())  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                p = _coconut_match_set_name_p  #81 (line in Coconut source)
                k = _coconut_match_set_name_k  #81 (line in Coconut source)
                r = _coconut_match_set_name_r  #81 (line in Coconut source)

                if TYPE_CHECKING:  #81 (line in Coconut source)
                    return r % 2 == 1 and generates(p, k, r)  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut_tail_operand_0 = r % 2 == 1  #81 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #81 (line in Coconut source)
                        return _coconut_tail_operand_0  #81 (line in Coconut source)
                    return _coconut_tail_call_of(generates)(p, k, r)  #81 (line in Coconut source)




        if not _coconut_match_check_0:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def is_generator', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #76 (line in Coconut source)




@_coconut_tco  #84 (line in Coconut source)
def isPrimitiveRoot(group: CyclicGroup, x: Mod) -> Maybe[PrimitiveRoot]:  #84 (line in Coconut source)
    """
    isPrimitiveRoot :: (Integral a, UniqueFactorisation a) => CyclicGroup a m -> Mod m -> Maybe (PrimitiveRoot m)
    -- for the cyclic group of x's modulus (from Moduli.Singleton)
    """  #88 (line in Coconut source)
    if is_generator(group, x.unMod):  #89 (line in Coconut source)
        return _coconut_tail_call_of(Just)(PrimitiveRoot(MultMod(x)))  #89 (line in Coconut source)
    return nothing  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrimitiveRoot)  #84 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def discreteLogarithm(group: CyclicGroup, root: PrimitiveRoot, x: MultMod) -> int:  #92 (line in Coconut source)
        """
    discreteLogarithm :: CyclicGroup Integer m -> PrimitiveRoot m -> MultMod m -> Natural
    -- the n with root ** n == x, in about O(sqrt(p)) for the largest prime p whose power is the
    --  modulus
    """  #92 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #92 (line in Coconut source)
            if _coconut.isinstance(group, _coconut.unhandled_data_type(CG2, 0)[0] or CG2) or _coconut.isinstance(group, _coconut.unhandled_data_type(CG4, 0)[0] or CG4) or _coconut.isinstance(group, _coconut.unhandled_data_type(CGOddPrimePower, 2)[0] or CGOddPrimePower) and _coconut.isinstance(group, _coconut.unhandled_data_type(CGDoubleOddPrimePower, 2)[0] or CGDoubleOddPrimePower):  #92 (line in Coconut source)
                pass  #92 (line in Coconut source)
            elif _coconut.isinstance(group, _coconut.unhandled_data_type(CGOddPrimePower, 2)[0] or CGOddPrimePower):  #92 (line in Coconut source)
                _coconut.match_unhandled(group)  #92 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(CGOddPrimePower)(group))[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Prime, 1)[0] or Prime):  #92 (line in Coconut source)
                    pass  #92 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #92 (line in Coconut source)
            elif _coconut.isinstance(group, _coconut.unhandled_data_type(CGDoubleOddPrimePower, 2)[0] or CGDoubleOddPrimePower):  #92 (line in Coconut source)
                _coconut.match_unhandled(group)  #92 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(CGDoubleOddPrimePower)(group))[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Prime, 1)[0] or Prime):  #92 (line in Coconut source)
                    pass  #92 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #92 (line in Coconut source)
            else:  #92 (line in Coconut source)
                _coconut.match_must_be_total(group)  #92 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, CG2, 'CG2', 0)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, CG4, 'CG4', 0)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, CGOddPrimePower, 'CGOddPrimePower', 2)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(CG2, _coconut.typing.cast(CG2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #99 (line in Coconut source)
        if _coconut.is_instance(group, _coconut_case_instance_2):  #99 (line in Coconut source)
            return 0  #99 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(CG4, _coconut.typing.cast(CG4, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
        if _coconut.is_instance(group, _coconut_case_instance_3):  #100 (line in Coconut source)
            return x.multElement.unMod // 2  #100 (line in Coconut source)
        if _coconut.isinstance(group, CGOddPrimePower) and _coconut.bool():  #101 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(CGOddPrimePower)(group))[0]  #101 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Prime)  #101 (line in Coconut source)
            _coconut_case_p_2 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(_coconut_case_item_2))[0]  #101 (line in Coconut source)
            _coconut_case_k_2 = _coconut.data_fields_tuple(_coconut.fields_of(CGOddPrimePower)(group))[1]  #101 (line in Coconut source)
            return _logarithm(_coconut_case_p_2, _coconut_case_k_2, root, x)  #101 (line in Coconut source)
        if _coconut.isinstance(group, CGDoubleOddPrimePower) and _coconut.bool():  #102 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(CGDoubleOddPrimePower)(group))[0]  #102 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Prime)  #102 (line in Coconut source)
            _coconut_case_p_3 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(_coconut_case_item_3))[0]  #102 (line in Coconut source)
            _coconut_case_k_3 = _coconut.data_fields_tuple(_coconut.fields_of(CGDoubleOddPrimePower)(group))[1]  #102 (line in Coconut source)
            return _logarithm(_coconut_case_p_3, _coconut_case_k_3, root, x)  #102 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('1 group, root, x', {"group": 'CyclicGroup', "root": 'PrimitiveRoot', "x": 'MultMod', "return": 'int'})  #92 (line in Coconut source)
    def discreteLogarithm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """
    discreteLogarithm :: CyclicGroup Integer m -> PrimitiveRoot m -> MultMod m -> Natural
    -- the n with root ** n == x, in about O(sqrt(p)) for the largest prime p whose power is the
    --  modulus
    """  #92 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not TYPE_CHECKING:  #92 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_sentinel  #92 (line in Coconut source)
        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if _coconut_match_args_len == 3:  #99 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, CG2 if TYPE_CHECKING or _coconut_type(CG2) is _coconut_type else _coconut_checkable(CG2)):  #99 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, CG2, 'CG2', 0)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #99 (line in Coconut source)
                        _coconut_match_check_1 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, CG2, 'CG2', 0, ())  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)

                return 0  #99 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, CG4 if TYPE_CHECKING or _coconut_type(CG4) is _coconut_type else _coconut_checkable(CG4)):  #100 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, CG4, 'CG4', 0)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #100 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #100 (line in Coconut source)
                        _coconut_match_check_1 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, CG4, 'CG4', 0, ())  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)

                return x.multElement.unMod // 2  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("root" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("root")  #101 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, CGOddPrimePower if TYPE_CHECKING or _coconut_type(CGOddPrimePower) is _coconut_type else _coconut_checkable(CGOddPrimePower)):  #101 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_22, CGOddPrimePower, 'CGOddPrimePower', 2)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    _coconut_match_set_name_root = _coconut_match_temp_23  #101 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #101 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #101 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25[0]  #101 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_25[1]  #101 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_26, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime)):  #101 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_26, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #101 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_16[0]  #101 (line in Coconut source)
                                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                    _coconut_match_check_1 = True  #101 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #101 (line in Coconut source)
                                _coconut_match_check_1 = None  #101 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_26, Prime, 'Prime', 1, ())  #101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #101 (line in Coconut source)
                        _coconut_match_check_1 = None  #101 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, CGOddPrimePower, 'CGOddPrimePower', 2, ())  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                p = _coconut_match_set_name_p  #101 (line in Coconut source)
                k = _coconut_match_set_name_k  #101 (line in Coconut source)
                root = _coconut_match_set_name_root  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)

                return _coconut_tail_call_of(_logarithm)(p, k, root, x)  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("root" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("root")  #102 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, CGDoubleOddPrimePower if TYPE_CHECKING or _coconut_type(CGDoubleOddPrimePower) is _coconut_type else _coconut_checkable(CGDoubleOddPrimePower)):  #102 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_27, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    _coconut_match_set_name_root = _coconut_match_temp_28  #102 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #102 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #102 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30[0]  #102 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_30[1]  #102 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_31 or _coconut.isinstance(_coconut_match_temp_31, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))):  #102 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Prime, 'Prime', 1) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_31 else _coconut_match_temp_31  # type: _coconut_matched_fields  #102 (line in Coconut source)
                            if _coconut_match_temp_32 is not None:  #102 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_32[0]  #102 (line in Coconut source)
                                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                    _coconut_match_check_1 = True  #102 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #102 (line in Coconut source)
                                _coconut_match_check_1 = None  #102 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_31, Prime, 'Prime', 1, ())  #102 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #102 (line in Coconut source)
                        _coconut_match_check_1 = None  #102 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2, ())  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                p = _coconut_match_set_name_p  #102 (line in Coconut source)
                k = _coconut_match_set_name_k  #102 (line in Coconut source)
                root = _coconut_match_set_name_root  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)

                return _coconut_tail_call_of(_logarithm)(p, k, root, x)  #102 (line in Coconut source)



        if not _coconut_match_check_1:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def discreteLogarithm', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #92 (line in Coconut source)




@_coconut_tco  #105 (line in Coconut source)
def _logarithm(  #105 (line in Coconut source)
    p: int,  #106 (line in Coconut source)
    k: int,  #107 (line in Coconut source)
    root: PrimitiveRoot,  #108 (line in Coconut source)
    x: MultMod  #109 (line in Coconut source)
    ) -> int:  #110 (line in Coconut source)
    return _coconut_tail_call_of(discrete_logarithm)(  #110 (line in Coconut source)
        p, k, root.unPrimitiveRoot.multElement.unMod, x.multElement.unMod)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logarithm)  #105 (line in Coconut source)


def discrete_logarithm(p: int, k: int, a: int, b: int) -> int:  #115 (line in Coconut source)
    """The n with a ** n == b by the modulus p ** k, by Bach's method if k > 1."""  #116 (line in Coconut source)
    from prelude.Math.NumberTheory.Moduli.Chinese import chinese  #117 (line in Coconut source)

    base = _discrete_logarithm(p, a % p, b % p)  #119 (line in Coconut source)
    if k == 1:  #120 (line in Coconut source)
        return base  #121 (line in Coconut source)
    m = p**(k - 1)  #122 (line in Coconut source)
    part = _theta(p, m, b) * pow(_theta(p, m, a), -1, m) % m  #123 (line in Coconut source)
    _coconut_case_match_to_0 = chinese((base, p - 1), (part, m))  #124 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_match_set_name_n = _coconut.unmatched  #125 (line in Coconut source)
        _coconut_match_set_name_order = _coconut.unmatched  #125 (line in Coconut source)
        n = _coconut.unmatched  #125 (line in Coconut source)
        order = _coconut.unmatched  #125 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #125 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #125 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_temp_33[0]  #125 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2):  #125 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_34[0]  #125 (line in Coconut source)
                _coconut_match_set_name_order = _coconut_match_temp_34[1]  #125 (line in Coconut source)
                _coconut_case_match_check_0 = True  #125 (line in Coconut source)
    if _coconut_case_match_check_0:  #125 (line in Coconut source)
        n = _coconut_match_set_name_n  #125 (line in Coconut source)
        order = _coconut_match_set_name_order  #125 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #125 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((n, order))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
        return n % order  #126 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #127 (line in Coconut source)
        error("discreteLogarithm: the logarithms don't fit together")  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discrete_logarithm)  #115 (line in Coconut source)


def _theta(p: int, m: int, a: int) -> int:  #131 (line in Coconut source)
    return (pow(a, m * (p - 1), m * m * p) - 1) // (m * p) % m  #132 (line in Coconut source)


#: up to this, a table of the baby steps is small enough
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_theta)  #131 (line in Coconut source)


_TABLE_LIMIT = 10**12  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _discrete_logarithm(p: int, a: int, b: int) -> int:  #139 (line in Coconut source)
    if p < _TABLE_LIMIT:  #140 (line in Coconut source)
        return _coconut_tail_call_of(_baby_steps)(p, a, b)  #140 (line in Coconut source)
    return _coconut_tail_call_of(_pollard)(p, a, b)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discrete_logarithm)  #139 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _baby_steps(p: int, a: int, b: int) -> int:  #143 (line in Coconut source)
    """Shanks's baby steps and giant steps: n as i * m + j."""  #144 (line in Coconut source)
    m = _isqrt(max(p - 2, 0)) + 1  #145 (line in Coconut source)
    babies = {x: j for j, x in enumerate(_coconut_iter_getitem(iterate(lambda x: x * a % p, 1 % p), _coconut.slice(None, m)))}  #146 (line in Coconut source)
    giant = pow(a, -m, p)  #147 (line in Coconut source)
    found = (  #148 (line in Coconut source)
        i * m + babies[x]  #149 (line in Coconut source)
        for i, x in enumerate(_coconut_iter_getitem(iterate(lambda x: x * giant % p, b), _coconut.slice(None, m)))  #150 (line in Coconut source)
        if x in babies)  #151 (line in Coconut source)
    n = next(found, None)  #153 (line in Coconut source)
    if n is not None:  #154 (line in Coconut source)
        return n  #154 (line in Coconut source)
    return _coconut_tail_call_of(error)("discreteLogarithm: not a primitive root")  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_baby_steps)  #143 (line in Coconut source)


def _pollard(p: int, a: int, b: int) -> int:  #157 (line in Coconut source)
    """
    Pollard's rho: a walk through a ** i * b ** j that looks random, until it meets itself, which
    gives an equation for the logarithm.
    """  #161 (line in Coconut source)
    from prelude.Math.NumberTheory.Moduli.Equations import solve_linear  #162 (line in Coconut source)

    n = p - 1  #164 (line in Coconut source)

    def step(state: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #166 (line in Coconut source)
        x, i, j = state  #167 (line in Coconut source)
        _coconut_case_match_to_1 = x % 3  #168 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #169 (line in Coconut source)
        if _coconut_case_match_to_1 == 0:  #169 (line in Coconut source)
            _coconut_case_match_check_1 = True  #169 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #169 (line in Coconut source)
            return (x * x % p, 2 * i % n, 2 * j % n)  #170 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #171 (line in Coconut source)
            if _coconut_case_match_to_1 == 1:  #171 (line in Coconut source)
                _coconut_case_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #171 (line in Coconut source)
                return (a * x % p, (i + 1) % n, j)  #172 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #173 (line in Coconut source)
            return (b * x % p, i, (j + 1) % n)  #174 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #166 (line in Coconut source)


    @_coconut_tco  #176 (line in Coconut source)
    def solutions(start: _coconut.typing.Sequence[int]) -> _coconut.typing.Iterable[int]:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((step(t), step(step(h)))) for [t, h] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #180 (line in Coconut source)
        else:  #177 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #177 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
                if TYPE_CHECKING:  #177 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut.unmatched  #177 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut.unmatched  #177 (line in Coconut source)
                    t = _coconut.unmatched  #177 (line in Coconut source)
                    h = _coconut.unmatched  #177 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #177 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((t, h))', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #177 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 2)):  #177 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((t, h))', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_35[0]  #177 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_temp_35[1]  #177 (line in Coconut source)
                if _coconut_match_kwargs:  #177 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((t, h))', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)
                t = _coconut_match_set_name_t  #177 (line in Coconut source)
                h = _coconut_match_set_name_h  #177 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #177 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((t, h))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
                return (step(t), step(step(h)))  #180 (line in Coconut source)

        tortoise, hare = next(  #177 (line in Coconut source)
            ((t, h)  #178 (line in Coconut source)
            for t, h in iterate(  #179 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([((step(t), step(step(h)))) for [t, h] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #180 (line in Coconut source)
                (step(start), step(step(start))))  #181 (line in Coconut source)
            if t[0] == h[0]))  #183 (line in Coconut source)
        _, i1, j1 = tortoise  #185 (line in Coconut source)
        _, i2, j2 = hare  #186 (line in Coconut source)
        if _gcd(j1 - j2, n) < _isqrt(n):  #188 (line in Coconut source)
            return _coconut_tail_call_of(solve_linear)(n, j1 - j2, i1 - i2)  #188 (line in Coconut source)
        return []  #188 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(solutions, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #176 (line in Coconut source)


    starts = (  #191 (line in Coconut source)
        (pow(a, i, p) * pow(b, j, p) % p, i, j) for i in count() for j in range(i + 1))  #192 (line in Coconut source)
    return next((x for start in starts for x in solutions(start) if pow(a, x, p) == b))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pollard)  #157 (line in Coconut source)


__all__ = [  #197 (line in Coconut source)
    "MultMod",  #198 (line in Coconut source)
    "isMultElement",  #199 (line in Coconut source)
    "invertGroup",  #200 (line in Coconut source)
    "PrimitiveRoot",  #201 (line in Coconut source)
    "isPrimitiveRoot",  #202 (line in Coconut source)
    "discreteLogarithm"]  #203 (line in Coconut source)
