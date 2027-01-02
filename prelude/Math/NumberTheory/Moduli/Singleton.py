#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x64b317d1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Moduli/Singleton.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Moduli.Singleton (from arithmoi): what the factors of a modulus say about it.

In Haskell, these have the modulus in their types, so that a function can ask for the factors of
the very modulus that a Mod has. Here, they're made from it:

    sqrtsMod(sfactors(60), Mod(1, 60))
    cyclicGroup(169)                    # Just (CGOddPrimePower (Prime 13) 2)
    cyclicGroup(52)                     # Nothing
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



from prelude.Math.NumberTheory.Primes.Types import factorise  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import isPrime  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Roots import highestPower  #13 (line in Coconut source)
from prelude.base.deriving import deriving  #14 (line in Coconut source)
from prelude.base.deriving import Ord  #14 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)


@deriving(Ord)  #18 (line in Coconut source)
class SFactors(_coconut.NamedTuple("SFactors", [("unSFactors", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Prime[int], int])]')])):  #19 (line in Coconut source)
    """
    newtype SFactors a m = SFactors { unSFactors :: [(Prime a, Word)] }
    -- the factors of a modulus
    """  #23 (line in Coconut source)


    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('unSFactors',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        unSFactors: _coconut.typing.Sequence[(_coconut.typing.Tuple[Prime[int], int])]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSFactors,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSFactors',))  #19 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def sfactors(m: int) -> SFactors:  #26 (line in Coconut source)
    """
    sfactors :: (Ord a, UniqueFactorisation a, KnownNat m) => SFactors a m
    -- of the modulus m, which take as long to find as factorise does
    """  #30 (line in Coconut source)
    if m < 1:  #31 (line in Coconut source)
        return _coconut_tail_call_of(error)("sfactors: modulo must be positive")  #32 (line in Coconut source)
    return _coconut_tail_call_of(SFactors)(list(factorise(m)))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfactors)  #26 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def someSFactors(factors: _coconut.typing.Iterable[(_coconut.typing.Tuple[Prime[int], int])]) -> SFactors:  #36 (line in Coconut source)
    """
    someSFactors :: (Ord a, Num a) => [(Prime a, Word)] -> Some (SFactors a)
    -- from factors that are known already
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(SFactors)(  #41 (line in Coconut source)
        (sorted)  #42 (line in Coconut source)
        (  #41 (line in Coconut source)
        collectby((_coconut.operator.itemgetter((0))), factors, value_func=(_coconut.operator.itemgetter((1))), reduce_func=(_coconut.operator.add)).items()))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someSFactors)  #36 (line in Coconut source)


@deriving(Ord)  #46 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('CyclicGroup'))  #47 (line in Coconut source)
class _coconut_union_CyclicGroup(_coconut.union_base):  #47 (line in Coconut source)
    """
    data CyclicGroup a m = CG2 | CG4 | CGOddPrimePower (Prime a) Word | CGDoubleOddPrimePower (Prime a) Word
    -- a modulus whose invertible residues are the powers of one of them: 2, 4, p ** k, or
    --  2 * p ** k, for an odd prime p
    """  #52 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CG2], _coconut.typing.Type[CG4], _coconut.typing.Type[CGOddPrimePower], _coconut.typing.Type[CGDoubleOddPrimePower]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CyclicGroup]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('CG2', 'CG4', 'CGOddPrimePower', 'CGDoubleOddPrimePower')  #47 (line in Coconut source)
class CG2(_coconut_union_CyclicGroup, _coconut.collections.namedtuple("CG2", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)


class CG4(_coconut_union_CyclicGroup, _coconut.collections.namedtuple("CG4", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)


class CGOddPrimePower(_coconut_union_CyclicGroup, _coconut.NamedTuple("CGOddPrimePower", [("prime", 'Prime[int]'), ("power", 'int')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('prime', 'power')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        prime: Prime[int]  #57 (line in Coconut source)
        power: int  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prime, power,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prime', 'power'))  #57 (line in Coconut source)

class CGDoubleOddPrimePower(_coconut_union_CyclicGroup, _coconut.NamedTuple("CGDoubleOddPrimePower", [("prime", 'Prime[int]'), ("power", 'int')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('prime', 'power')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        prime: Prime[int]  #59 (line in Coconut source)
        power: int  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prime, power,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prime', 'power'))  #59 (line in Coconut source)


if TYPE_CHECKING:  #47 (line in Coconut source)
    CyclicGroup: _coconut.typing.TypeAlias = CG2 | CG4 | CGOddPrimePower | CGDoubleOddPrimePower  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_CyclicGroup.__union_variants__ = (CG2, CG4, CGOddPrimePower, CGDoubleOddPrimePower)  #47 (line in Coconut source)
    _coconut_union_CyclicGroup.__union__ = _coconut_union_CyclicGroup  #47 (line in Coconut source)
    CyclicGroup = _coconut_union_CyclicGroup  #47 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def _odd_prime_power(n: int) -> Maybe[(_coconut.typing.Tuple[Prime[int], int])]:  #62 (line in Coconut source)
    if n < 3 or n % 2 == 0:  #63 (line in Coconut source)
        return nothing  #64 (line in Coconut source)
    base, k = highestPower(n)  #65 (line in Coconut source)
    _coconut_case_match_to_0 = isPrime(base)  #66 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #67 (line in Coconut source)
        p = _coconut.unmatched  #67 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #67 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #67 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_0[0]  #67 (line in Coconut source)
            _coconut_case_match_check_0 = True  #67 (line in Coconut source)
    if _coconut_case_match_check_0:  #67 (line in Coconut source)
        p = _coconut_match_set_name_p  #67 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
        return _coconut_tail_call_of(Just)((p, k))  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
        return nothing  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_odd_prime_power)  #62 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _group_of(kind: _coconut.typing.Callable[[Prime[int], int], CyclicGroup], n: int) -> Maybe[CyclicGroup]:  #73 (line in Coconut source)
    _coconut_case_match_to_1 = _odd_prime_power(n)  #74 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #75 (line in Coconut source)
        _coconut_match_set_name_k = _coconut.unmatched  #75 (line in Coconut source)
        p = _coconut.unmatched  #75 (line in Coconut source)
        k = _coconut.unmatched  #75 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #75 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #75 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #75 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #75 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2[0]  #75 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_2[1]  #75 (line in Coconut source)
                _coconut_case_match_check_1 = True  #75 (line in Coconut source)
    if _coconut_case_match_check_1:  #75 (line in Coconut source)
        p = _coconut_match_set_name_p  #75 (line in Coconut source)
        k = _coconut_match_set_name_k  #75 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #75 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((p, k))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Just)(kind(p, k))  #76 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #77 (line in Coconut source)
        return nothing  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_of)  #73 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def cyclicGroup(m: int) -> Maybe[CyclicGroup]:  #81 (line in Coconut source)
        """
    cyclicGroup :: (Integral a, UniqueFactorisation a, KnownNat m) => Maybe (CyclicGroup a m)
    -- of the modulus m, if it's cyclic. (This only has to find a root of m, so it doesn't take
    --  long, unlike factoring.)
    """  #81 (line in Coconut source)

        if m == 2:  #88 (line in Coconut source)
            return Just(CG2())  #88 (line in Coconut source)
        if m == 4:  #89 (line in Coconut source)
            return Just(CG4())  #89 (line in Coconut source)
        if m % 2 == 0:  #90 (line in Coconut source)
            return _group_of(CGDoubleOddPrimePower, m // 2)  #90 (line in Coconut source)
        return _group_of(CGOddPrimePower, m)  #91 (line in Coconut source)


#: cyclicGroupFromModulo :: (Integral a, UniqueFactorisation a) => a -> Maybe (Some (CyclicGroup a))
else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'int', "return": 'Maybe[CyclicGroup]'})  #81 (line in Coconut source)
    def cyclicGroup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """
    cyclicGroup :: (Integral a, UniqueFactorisation a, KnownNat m) => Maybe (CyclicGroup a m)
    -- of the modulus m, if it's cyclic. (This only has to find a root of m, so it doesn't take
    --  long, unlike factoring.)
    """  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                if _coconut_match_args[0] == 2:  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)

                return _coconut_tail_call_of(Just)(CG2())  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                if _coconut_match_args[0] == 4:  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)

                return _coconut_tail_call_of(Just)(CG4())  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #90 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_3  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                m = _coconut_match_set_name_m  #90 (line in Coconut source)
                if m % 2 == 0:  #90 (line in Coconut source)

                    return _coconut_tail_call_of(_group_of)(CGDoubleOddPrimePower, m // 2)  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut_match_check_0 = False  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #91 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_4  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                m = _coconut_match_set_name_m  #91 (line in Coconut source)

                return _coconut_tail_call_of(_group_of)(CGOddPrimePower, m)  #91 (line in Coconut source)




        if _coconut_match_check_0 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cyclicGroup', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




cyclicGroupFromModulo = cyclicGroup  #95 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def cyclicGroupFromFactors(factors: _coconut.typing.Sequence[(_coconut.typing.Tuple[Prime[int], int])]) -> Maybe[CyclicGroup]:  #98 (line in Coconut source)
        """
    cyclicGroupFromFactors :: (Eq a, Num a) => [(Prime a, Word)] -> Maybe (Some (CyclicGroup a))
    """  #98 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((factors,)))  #103 (line in Coconut source)
        if _coconut.isinstance(factors, _coconut.abc.Sequence) and not _coconut.isinstance(factors, (_coconut.str, _coconut.bytes)) and _coconut.len(factors) == 1 and _coconut.bool():  #103 (line in Coconut source)
            _coconut_case_item_0 = factors[0]  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #103 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #103 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Prime)  #103 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(_coconut_case_item_1))[0]  #103 (line in Coconut source)
            assert _coconut_case_item_2 == 2  #103 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
            assert _coconut_case_item_3 == 1  #103 (line in Coconut source)
            return Just(CG2())  #103 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((factors,)))  #104 (line in Coconut source)
        if _coconut.isinstance(factors, _coconut.abc.Sequence) and not _coconut.isinstance(factors, (_coconut.str, _coconut.bytes)) and _coconut.len(factors) == 1 and _coconut.bool():  #104 (line in Coconut source)
            _coconut_case_item_4 = factors[0]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #104 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #104 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Prime)  #104 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(_coconut_case_item_5))[0]  #104 (line in Coconut source)
            assert _coconut_case_item_6 == 2  #104 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            assert _coconut_case_item_7 == 2  #104 (line in Coconut source)
            return Just(CG4())  #104 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((factors,)))  #105 (line in Coconut source)
        if _coconut.isinstance(factors, _coconut.abc.Sequence) and not _coconut.isinstance(factors, (_coconut.str, _coconut.bytes)) and _coconut.len(factors) == 1 and _coconut.bool():  #105 (line in Coconut source)
            _coconut_case_item_8 = factors[0]  # pyright: ignore[reportGeneralTypeIssues]  #105 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #105 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #105 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #105 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Prime)  #105 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(_coconut_case_item_9))[0]  #105 (line in Coconut source)
            assert _coconut_case_item_10 == 2  #105 (line in Coconut source)
            return nothing  #105 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((factors,)))  #106 (line in Coconut source)
        if _coconut.isinstance(factors, _coconut.abc.Sequence) and not _coconut.isinstance(factors, (_coconut.str, _coconut.bytes)) and _coconut.len(factors) == 1 and _coconut.bool():  #106 (line in Coconut source)
            _coconut_case_item_11 = factors[0]  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #106 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 2  #106 (line in Coconut source)
            _coconut_case_p_0 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            _coconut_case_k_0 = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            return Just(CGOddPrimePower(_coconut_case_p_0, _coconut_case_k_0))  #106 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((factors,)))  #107 (line in Coconut source)
        if _coconut.isinstance(factors, _coconut.abc.Sequence) and not _coconut.isinstance(factors, (_coconut.str, _coconut.bytes)) and _coconut.len(factors) == 2 and _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_item_12 = factors[0]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #107 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 2  #107 (line in Coconut source)
            _coconut_case_item_13 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Prime)  #107 (line in Coconut source)
            _coconut_case_item_14 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(_coconut_case_item_13))[0]  #107 (line in Coconut source)
            assert _coconut_case_item_14 == 2  #107 (line in Coconut source)
            _coconut_case_item_15 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            assert _coconut_case_item_15 == 1  #107 (line in Coconut source)
            _coconut_case_item_16 = factors[1]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #107 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #107 (line in Coconut source)
            _coconut_case_p_1 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            _coconut_case_k_1 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            return Just(CGDoubleOddPrimePower(_coconut_case_p_1, _coconut_case_k_1))  #107 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((factors,)))  #108 (line in Coconut source)
        if _coconut.isinstance(factors, _coconut.abc.Sequence) and not _coconut.isinstance(factors, (_coconut.str, _coconut.bytes)) and _coconut.len(factors) == 2 and _coconut.bool():  #108 (line in Coconut source)
            _coconut_case_item_17 = factors[0]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_17, (_coconut.str, _coconut.bytes))  #108 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 2  #108 (line in Coconut source)
            _coconut_case_item_18 = factors[1]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_18, (_coconut.str, _coconut.bytes))  #108 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_18) == 2  #108 (line in Coconut source)
            _coconut_case_item_19 = _coconut_case_item_18[0]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, Prime)  #108 (line in Coconut source)
            _coconut_case_item_20 = _coconut.data_fields_tuple(_coconut.fields_of(Prime)(_coconut_case_item_19))[0]  #108 (line in Coconut source)
            assert _coconut_case_item_20 == 2  #108 (line in Coconut source)
            _coconut_case_item_21 = _coconut_case_item_18[1]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            assert _coconut_case_item_21 == 1  #108 (line in Coconut source)
            _coconut_case_p_2 = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            _coconut_case_k_2 = _coconut_case_item_17[1]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            return Just(CGDoubleOddPrimePower(_coconut_case_p_2, _coconut_case_k_2))  #108 (line in Coconut source)
        return nothing  #109 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('1 factors', {"factors": '_coconut.typing.Sequence[(_coconut.typing.Tuple[Prime[int], int])]', "return": 'Maybe[CyclicGroup]'})  #98 (line in Coconut source)
    def cyclicGroupFromFactors(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """
    cyclicGroupFromFactors :: (Eq a, Num a) => [(Prime a, Word)] -> Maybe (Some (CyclicGroup a))
    """  #98 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_sentinel  #98 (line in Coconut source)
        if not _coconut_match_check_1:  #103 (line in Coconut source)
            if not TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #103 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #103 (line in Coconut source)
                if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #103 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 1):  #103 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #103 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[1] == 1):  #103 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[0]  #103 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime)):  #103 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_8, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                                if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] == 2):  #103 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                        _coconut_match_check_1 = True  #103 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #103 (line in Coconut source)
                                    _coconut_match_check_1 = None  #103 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_8, Prime, 'Prime', 1, ())  #103 (line in Coconut source)
                if _coconut_match_check_1:  #103 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #103 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(Prime(2), 1)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(CG2())  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #104 (line in Coconut source)
                if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #104 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 1):  #104 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #104 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2) and (_coconut_match_temp_10[1] == 2):  #104 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10[0]  #104 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_11 or _coconut.isinstance(_coconut_match_temp_11, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))):  #104 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Prime, 'Prime', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_11 else _coconut_match_temp_11  # type: _coconut_matched_fields  #104 (line in Coconut source)
                                if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[0] == 2):  #104 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                        _coconut_match_check_1 = True  #104 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #104 (line in Coconut source)
                                    _coconut_match_check_1 = None  #104 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_11, Prime, 'Prime', 1, ())  #104 (line in Coconut source)
                if _coconut_match_check_1:  #104 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #104 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(Prime(2), 2)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(CG4())  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #105 (line in Coconut source)
                if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #105 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 1):  #105 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #105 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2):  #105 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #105 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_15 or _coconut.isinstance(_coconut_match_temp_15, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))):  #105 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Prime, 'Prime', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_15 else _coconut_match_temp_15  # type: _coconut_matched_fields  #105 (line in Coconut source)
                                if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == 2):  #105 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                        _coconut_match_check_1 = True  #105 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #105 (line in Coconut source)
                                    _coconut_match_check_1 = None  #105 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_15, Prime, 'Prime', 1, ())  #105 (line in Coconut source)
                if _coconut_match_check_1:  #105 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #105 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(Prime(2), _)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #105 (line in Coconut source)

                    return nothing  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #106 (line in Coconut source)
                if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #106 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 1):  #106 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #106 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2):  #106 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_18[0]  #106 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_18[1]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_1 = True  #106 (line in Coconut source)
                if _coconut_match_check_1:  #106 (line in Coconut source)
                    p = _coconut_match_set_name_p  #106 (line in Coconut source)
                    k = _coconut_match_set_name_k  #106 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #106 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(p, k)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(CGOddPrimePower(p, k))  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2):  #107 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19[0]  #107 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_19[1]  #107 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2) and (_coconut_match_temp_20[1] == 1) and ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2):  #107 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_20[0]  #107 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_21[0]  #107 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_21[1]  #107 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_5 is _coconut_match_temp_22 or _coconut.isinstance(_coconut_match_temp_22, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime))):  #107 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Prime, 'Prime', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #107 (line in Coconut source)
                                if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_23[0] == 2):  #107 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                        _coconut_match_check_1 = True  #107 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #107 (line in Coconut source)
                                    _coconut_match_check_1 = None  #107 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_22, Prime, 'Prime', 1, ())  #107 (line in Coconut source)
                if _coconut_match_check_1:  #107 (line in Coconut source)
                    p = _coconut_match_set_name_p  #107 (line in Coconut source)
                    k = _coconut_match_set_name_k  #107 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #107 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(Prime(2), 1), (p, k)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(CGDoubleOddPrimePower(p, k))  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2):  #108 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24[0]  #108 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_24[1]  #108 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 2) and ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 2) and (_coconut_match_temp_26[1] == 1):  #108 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_25[0]  #108 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_25[1]  #108 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_26[0]  #108 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_27, Prime if TYPE_CHECKING or _coconut_type(Prime) is _coconut_type else _coconut_checkable(Prime)):  #108 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Prime, 'Prime', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                                if (_coconut_match_temp_28 is not None) and (_coconut_match_temp_28[0] == 2):  #108 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                        _coconut_match_check_1 = True  #108 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #108 (line in Coconut source)
                                    _coconut_match_check_1 = None  #108 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_27, Prime, 'Prime', 1, ())  #108 (line in Coconut source)
                if _coconut_match_check_1:  #108 (line in Coconut source)
                    p = _coconut_match_set_name_p  #108 (line in Coconut source)
                    k = _coconut_match_set_name_k  #108 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #108 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(p, k), (Prime(2), 1)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(CGDoubleOddPrimePower(p, k))  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)

                return nothing  #109 (line in Coconut source)



        if not _coconut_match_check_1:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cyclicGroupFromFactors', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #98 (line in Coconut source)




@_coconut_tco  #112 (line in Coconut source)
def sfactorsToCyclicGroup(factors: SFactors) -> Maybe[CyclicGroup]:  #112 (line in Coconut source)
    """
    sfactorsToCyclicGroup :: (Eq a, Num a) => SFactors a m -> Maybe (CyclicGroup a m)
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(cyclicGroupFromFactors)(factors.unSFactors)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfactorsToCyclicGroup)  #112 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def cyclicGroupToSFactors(group: CyclicGroup) -> SFactors:  #119 (line in Coconut source)
        """
    cyclicGroupToSFactors :: Num a => CyclicGroup a m -> SFactors a m
    """  #119 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #119 (line in Coconut source)
            if _coconut.isinstance(group, CG2) or _coconut.isinstance(group, CG4) or _coconut.isinstance(group, CGOddPrimePower) or _coconut.isinstance(group, CGDoubleOddPrimePower):  #119 (line in Coconut source)
                pass  #119 (line in Coconut source)
            else:  #119 (line in Coconut source)
                _coconut.match_must_be_total(group)  #119 (line in Coconut source)
        if _coconut.isinstance(group, CG2):  #124 (line in Coconut source)
            return SFactors([(Prime(2), 1),])  #124 (line in Coconut source)
        if _coconut.isinstance(group, CG4):  #125 (line in Coconut source)
            return SFactors([(Prime(2), 2),])  #125 (line in Coconut source)
        if _coconut.isinstance(group, CGOddPrimePower):  #126 (line in Coconut source)
            _coconut_case_p_3 = group.prime  #126 (line in Coconut source)
            _coconut_case_k_3 = group.power  #126 (line in Coconut source)
            return SFactors([(_coconut_case_p_3, _coconut_case_k_3),])  #126 (line in Coconut source)
        if _coconut.isinstance(group, CGDoubleOddPrimePower):  #127 (line in Coconut source)
            _coconut_case_p_4 = group.prime  #127 (line in Coconut source)
            _coconut_case_k_4 = group.power  #127 (line in Coconut source)
            return SFactors([(Prime(2), 1), (_coconut_case_p_4, _coconut_case_k_4)])  #127 (line in Coconut source)


        raise _coconut.NotImplementedError  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('1 group', {"group": 'CyclicGroup', "return": 'SFactors'})  #119 (line in Coconut source)
    def cyclicGroupToSFactors(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    cyclicGroupToSFactors :: Num a => CyclicGroup a m -> SFactors a m
    """  #119 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_2:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, CG2):  #124 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, CG2, 'CG2', 0)  #124 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)

                return _coconut_tail_call_of(SFactors)([(Prime(2), 1),])  #124 (line in Coconut source)

        if not _coconut_match_check_2:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, CG4):  #125 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, CG4, 'CG4', 0)  #125 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)

                return _coconut_tail_call_of(SFactors)([(Prime(2), 2),])  #125 (line in Coconut source)

        if not _coconut_match_check_2:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, CGOddPrimePower):  #126 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_33, CGOddPrimePower, 'CGOddPrimePower', 2)  #126 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_34[0]  #126 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_34[1]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_2 = True  #126 (line in Coconut source)
            if _coconut_match_check_2:  #126 (line in Coconut source)
                p = _coconut_match_set_name_p  #126 (line in Coconut source)
                k = _coconut_match_set_name_k  #126 (line in Coconut source)

                return _coconut_tail_call_of(SFactors)([(p, k),])  #126 (line in Coconut source)

        if not _coconut_match_check_2:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, CGDoubleOddPrimePower):  #127 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_35, CGDoubleOddPrimePower, 'CGDoubleOddPrimePower', 2)  #127 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_36[0]  #127 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_36[1]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_2 = True  #127 (line in Coconut source)
            if _coconut_match_check_2:  #127 (line in Coconut source)
                p = _coconut_match_set_name_p  #127 (line in Coconut source)
                k = _coconut_match_set_name_k  #127 (line in Coconut source)

                return _coconut_tail_call_of(SFactors)([(Prime(2), 1), (p, k)])  #127 (line in Coconut source)



        if _coconut_match_check_2 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cyclicGroupToSFactors', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




__all__ = [  #130 (line in Coconut source)
    "SFactors",  #131 (line in Coconut source)
    "sfactors",  #132 (line in Coconut source)
    "someSFactors",  #133 (line in Coconut source)
    "CyclicGroup",  #134 (line in Coconut source)
    "cyclicGroup",  #135 (line in Coconut source)
    "cyclicGroupFromFactors",  #136 (line in Coconut source)
    "cyclicGroupFromModulo",  #137 (line in Coconut source)
    "CG2",  #138 (line in Coconut source)
    "CG4",  #139 (line in Coconut source)
    "CGOddPrimePower",  #140 (line in Coconut source)
    "CGDoubleOddPrimePower",  #141 (line in Coconut source)
    "sfactorsToCyclicGroup",  #142 (line in Coconut source)
    "cyclicGroupToSFactors"]  #143 (line in Coconut source)
