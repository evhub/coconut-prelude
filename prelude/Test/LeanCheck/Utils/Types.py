#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b541d2b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Test/LeanCheck/Utils/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.LeanCheck.Utils.Types: types to test properties with.

Int1 to Word4 have few values, so a property can be checked for all of them,
and A to F stand for a function's type variables. The rest say which values of
another type are wanted: NoDup[int] lists without repetitions, X[Int] ints
that include the largest, and Lower lowercase letters. (In Haskell these wrap
the values; here the values are ordinary lists, ints, and strs.)

    def prop_head(xs: NoDup[int]) -> bool = nub(xs) == xs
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.Data.Int import FixedInt  #15 (line in Coconut source)
from prelude.Data.Int import Int  #15 (line in Coconut source)
from prelude.Data.Int import _IntBase  #15 (line in Coconut source)
from prelude.Test.LeanCheck.Core import Tiered  #16 (line in Coconut source)
from prelude.Test.LeanCheck.Core import _range  #16 (line in Coconut source)
from prelude.Test.LeanCheck.Core import listBounded  #16 (line in Coconut source)
from prelude.Test.LeanCheck.Core import listsOf  #16 (line in Coconut source)
from prelude.Test.LeanCheck.Core import mapT  #16 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiers  #16 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiersFrom  #16 (line in Coconut source)
from prelude.Test.LeanCheck.Core import toTiers  #16 (line in Coconut source)
from prelude.Test.LeanCheck.Core import _coconut_op_U2b_U7c  #16 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import bagCons  #26 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import mapCons  #26 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import noDupListCons  #26 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import setCons  #26 (line in Coconut source)
from prelude.typevars import Ta  #27 (line in Coconut source)
from prelude.typevars import Tb  #27 (line in Coconut source)


# Small types of numbers:


class Int1(FixedInt):  #33 (line in Coconut source)
    """Ints of one bit: -1 and 0."""  #34 (line in Coconut source)
    _bits = 1  #35 (line in Coconut source)


class Int2(FixedInt):  #38 (line in Coconut source)
    """Ints from -2 to 1, whose arithmetic wraps around."""  #39 (line in Coconut source)
    _bits = 2  #40 (line in Coconut source)


class Int3(FixedInt):  #43 (line in Coconut source)
    """Ints from -4 to 3, whose arithmetic wraps around."""  #44 (line in Coconut source)
    _bits = 3  #45 (line in Coconut source)


class Int4(FixedInt):  #48 (line in Coconut source)
    """Ints from -8 to 7, whose arithmetic wraps around."""  #49 (line in Coconut source)
    _bits = 4  #50 (line in Coconut source)


class Word1(FixedInt):  #53 (line in Coconut source)
    """Ints of one bit: 0 and 1."""  #54 (line in Coconut source)
    _bits = 1  #55 (line in Coconut source)
    _signed = False  #56 (line in Coconut source)


class Word2(FixedInt):  #59 (line in Coconut source)
    """Ints from 0 to 3, whose arithmetic wraps around."""  #60 (line in Coconut source)
    _bits = 2  #61 (line in Coconut source)
    _signed = False  #62 (line in Coconut source)


class Word3(FixedInt):  #65 (line in Coconut source)
    """Ints from 0 to 7, whose arithmetic wraps around."""  #66 (line in Coconut source)
    _bits = 3  #67 (line in Coconut source)
    _signed = False  #68 (line in Coconut source)


class Word4(FixedInt):  #71 (line in Coconut source)
    """Ints from 0 to 15, whose arithmetic wraps around."""  #72 (line in Coconut source)
    _bits = 4  #73 (line in Coconut source)
    _signed = False  #74 (line in Coconut source)


class Nat(_IntBase):  #77 (line in Coconut source)
    """Natural numbers: 0, 1, 2, … A difference that would be negative is 0."""  #78 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def __new__(cls, x: T.SupportsInt=0) -> T.Self:  #80 (line in Coconut source)
        return _coconut_tail_call_of(int.__new__)(cls, max(0, int(x)))  #80 (line in Coconut source)


    @staticmethod  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def __tiers__() -> Tiered[Nat]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(tiersFrom)(lambda n: [Nat(n),])  #83 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #83 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #83 (line in Coconut source)

class _Modular(_IntBase):  #86 (line in Coconut source)
    """The natural numbers below _count, whose arithmetic wraps around."""  #87 (line in Coconut source)
    _count: T.ClassVar[int] = 1  #88 (line in Coconut source)

    @_coconut_tco  #90 (line in Coconut source)
    def __new__(cls, x: T.SupportsInt=0) -> T.Self:  #90 (line in Coconut source)
        return _coconut_tail_call_of(int.__new__)(cls, int(x) % cls._count)  #91 (line in Coconut source)


    @classmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __minBound__(cls) -> T.Self:  #94 (line in Coconut source)
        return _coconut_tail_call_of(cls)(0)  #94 (line in Coconut source)


    @classmethod  #96 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def __maxBound__(cls) -> T.Self:  #97 (line in Coconut source)
        return _coconut_tail_call_of(cls)(cls._count - 1)  #97 (line in Coconut source)


    @classmethod  #99 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def __toEnum__(cls, n: int) -> T.Self:  #100 (line in Coconut source)
        return _coconut_tail_call_of(cls)(n)  #100 (line in Coconut source)


    @classmethod  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def __tiers__(cls) -> Tiered[T.Self]:  #103 (line in Coconut source)
        return _coconut_tail_call_of(toTiers)(listBounded(cls))  #103 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #103 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

class Nat1(_Modular):  #106 (line in Coconut source)
    """Natural numbers modulo 1: 0."""  #107 (line in Coconut source)


class Nat2(_Modular):  #110 (line in Coconut source)
    """Natural numbers modulo 2: 0 and 1."""  #111 (line in Coconut source)
    _count = 2  #112 (line in Coconut source)


class Nat3(_Modular):  #115 (line in Coconut source)
    """Natural numbers modulo 3: 0, 1, and 2."""  #116 (line in Coconut source)
    _count = 3  #117 (line in Coconut source)


class Nat4(_Modular):  #120 (line in Coconut source)
    """Natural numbers modulo 4: 0 to 3."""  #121 (line in Coconut source)
    _count = 4  #122 (line in Coconut source)


class Nat5(_Modular):  #125 (line in Coconut source)
    """Natural numbers modulo 5: 0 to 4."""  #126 (line in Coconut source)
    _count = 5  #127 (line in Coconut source)


class Nat6(_Modular):  #130 (line in Coconut source)
    """Natural numbers modulo 6: 0 to 5."""  #131 (line in Coconut source)
    _count = 6  #132 (line in Coconut source)


class Nat7(_Modular):  #135 (line in Coconut source)
    """Natural numbers modulo 7: 0 to 6."""  #136 (line in Coconut source)
    _count = 7  #137 (line in Coconut source)


class A(Nat6):  #140 (line in Coconut source)
    """
    A type to use for a function's type variable: to test map, say that its
    function is an A -> B.
    """  #144 (line in Coconut source)


class B(Nat6):  #147 (line in Coconut source)
    """A type for a second type variable."""  #148 (line in Coconut source)


class C(Nat6):  #151 (line in Coconut source)
    """A type for a third type variable."""  #152 (line in Coconut source)


class D(Nat6):  #155 (line in Coconut source)
    """A type for a fourth type variable."""  #156 (line in Coconut source)


class E(Nat6):  #159 (line in Coconut source)
    """A type for a fifth type variable."""  #160 (line in Coconut source)


class F(Nat6):  #163 (line in Coconut source)
    """A type for a sixth type variable."""  #164 (line in Coconut source)


# Lists:


class NoDup(T.List[Ta]):  #170 (line in Coconut source)
    """
    newtype NoDup a
    -- lists without repetitions
    """  #174 (line in Coconut source)

    @staticmethod  #176 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def __tiers__(tp: T.Any=int) -> Tiered[T.List[T.Any]]:  #177 (line in Coconut source)
        return _coconut_tail_call_of(noDupListCons)(list, tp)  #177 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #177 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #177 (line in Coconut source)

class Bag(T.List[Ta]):  #180 (line in Coconut source)
    """
    newtype Bag a
    -- lists whose order doesn't matter: each bag is found once
    """  #184 (line in Coconut source)

    @staticmethod  #186 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def __tiers__(tp: T.Any=int) -> Tiered[T.List[T.Any]]:  #187 (line in Coconut source)
        return _coconut_tail_call_of(bagCons)(list, tp)  #187 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #187 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #187 (line in Coconut source)

class Set(T.List[Ta]):  #190 (line in Coconut source)
    """
    newtype Set a
    -- lists without repetitions whose order doesn't matter: each set is found
    --  once
    """  #195 (line in Coconut source)

    @staticmethod  #197 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def __tiers__(tp: T.Any=int) -> Tiered[T.List[T.Any]]:  #198 (line in Coconut source)
        return _coconut_tail_call_of(setCons)(list, tp)  #198 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #198 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #198 (line in Coconut source)

class Map(T.List[T.Tuple[Ta, Tb]]):  #201 (line in Coconut source)
    """
    newtype Map a b
    -- lists of pairs with different keys, whose order doesn't matter
    """  #205 (line in Coconut source)

    @staticmethod  #207 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def __tiers__(key: T.Any=int, value: T.Any=int) -> Tiered[T.List[T.Any]]:  #208 (line in Coconut source)
        return _coconut_tail_call_of(mapCons)(list, key, value)  #209 (line in Coconut source)


    # Extreme numbers:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #209 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #209 (line in Coconut source)

class X(int, T.Generic[Ta]):  #215 (line in Coconut source)
    """
    newtype X a
    -- the numbers of a type with bounds, where the largest and smallest come
    --  early: 0, 1, -1, maxBound, minBound, 2, -2, maxBound - 1, …
    """  #220 (line in Coconut source)

    @staticmethod  #222 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    def __tiers__(tp: T.Any=Int) -> Tiered[T.Any]:  #223 (line in Coconut source)
        return _coconut_tail_call_of(toTiers)(_extreme(tp))  #223 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #223 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #223 (line in Coconut source)

class Xs(T.List[Ta]):  #226 (line in Coconut source)
    """
    newtype Xs a
    -- lists of extreme numbers
    """  #230 (line in Coconut source)

    @staticmethod  #232 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def __tiers__(tp: T.Any=Int) -> Tiered[T.List[T.Any]]:  #233 (line in Coconut source)
        return _coconut_tail_call_of(mapT)(  #233 (line in Coconut source)
            list, listsOf(tiers(T.cast(T.Any, X)[tp])))  #234 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #233 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #233 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def _extreme(tp: T.Any) -> T.Iterator[T.Any]:  #238 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = int(tp.__minBound__()), int(tp.__maxBound__())  #248 (line in Coconut source)
    _coconut_where_middle_0 = _coconut_where_high_0 // 3 * 2  #249 (line in Coconut source)


    if _coconut_where_high_0 - _coconut_where_low_0 < 4:  #239 (line in Coconut source)
        return _coconut_tail_call_of(listBounded)(tp)  #239 (line in Coconut source)
    return iter(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [tp(0),], lambda: map(tp, (_coconut_op_U2b_U7c)(_extremes(1, _coconut_where_high_0), _extremes(-1, _coconut_where_low_0))))))) if _coconut_where_low_0 < 0 else iter(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #240 (line in Coconut source)
            (lambda: [tp(0),],  #242 (line in Coconut source)
            lambda: map(  #243 (line in Coconut source)
                tp, _two_to_one(iter(range(1, _coconut_where_middle_0 + 1)), iter(range(_coconut_where_high_0, _coconut_where_middle_0, -1))))))))  #244 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extreme)  #238 (line in Coconut source)


def _extremes(near: int, far: int) -> T.Iterator[int]:  #252 (line in Coconut source)
    _coconut_where_middle_1 = near // 2 + far // 2 + (1 if near % 2 and far % 2 else 0)  #255 (line in Coconut source)
    _coconut_where_step_0 = 1 if far > near else -1  #256 (line in Coconut source)


    return iter((_coconut_op_U2b_U7c)(  #252 (line in Coconut source)
        range(near, _coconut_where_middle_1 + _coconut_where_step_0, _coconut_where_step_0), range(far, _coconut_where_middle_1, -_coconut_where_step_0)))  #253 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extremes)  #252 (line in Coconut source)


def _two_to_one(xs: T.Iterator[int], ys: T.Iterator[int]) -> T.Iterator[int]:  #259 (line in Coconut source)
    """Two of the first for each of the second."""  #260 (line in Coconut source)
    return (iter)(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: flatten(  #261 (line in Coconut source)
        ([*pair, *_coconut_iter_getitem(ys, _coconut.slice(None, 1))] for pair in groupsof(2, xs))),  #262 (line in Coconut source)
        _coconut_eager_thunk(lambda: ys)))))  #263 (line in Coconut source)


# Letters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_two_to_one)  #259 (line in Coconut source)


class _Letters(str):  #269 (line in Coconut source)
    """Some of the letters, each of which is an ordinary str."""  #270 (line in Coconut source)
    _letters: T.ClassVar[str] = ""  #271 (line in Coconut source)

    @classmethod  #273 (line in Coconut source)
    @_coconut_tco  #274 (line in Coconut source)
    def __tiers__(cls) -> Tiered[str]:  #274 (line in Coconut source)
        return _coconut_tail_call_of(toTiers)(cls._letters)  #274 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #274 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #274 (line in Coconut source)

class _Strings(str):  #277 (line in Coconut source)
    """Strs of some of the letters."""  #278 (line in Coconut source)
    _letter: T.ClassVar[T.Any] = _Letters  #279 (line in Coconut source)

    @classmethod  #281 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def __tiers__(cls) -> Tiered[str]:  #282 (line in Coconut source)
        return _coconut_tail_call_of(mapT)("".join, listsOf(tiers(cls._letter)))  #282 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #282 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #282 (line in Coconut source)

_LOWER: str = "".join(_range("a", "z"))  #285 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #285 (line in Coconut source)
_UPPER: str = "".join(_range("A", "Z"))  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)
_DIGITS: str = "".join(_range("0", "9"))  #287 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #287 (line in Coconut source)


class Space(_Letters):  #290 (line in Coconut source)
    """Spaces of any kind."""  #291 (line in Coconut source)
    _letters = " \t\n\r\f\v"  #292 (line in Coconut source)


class Lower(_Letters):  #295 (line in Coconut source)
    """Lowercase letters."""  #296 (line in Coconut source)
    _letters = _LOWER  #297 (line in Coconut source)


class Upper(_Letters):  #300 (line in Coconut source)
    """Uppercase letters."""  #301 (line in Coconut source)
    _letters = _UPPER  #302 (line in Coconut source)


class Alpha(_Letters):  #305 (line in Coconut source)
    """Letters: aAbBcC…"""  #306 (line in Coconut source)
    _letters = "".join((_coconut_op_U2b_U7c)(_LOWER, _UPPER))  #307 (line in Coconut source)


class Letter(Alpha):  #310 (line in Coconut source)
    """Letters, as Alpha."""  #311 (line in Coconut source)


class Digit(_Letters):  #314 (line in Coconut source)
    """Digits."""  #315 (line in Coconut source)
    _letters = _DIGITS  #316 (line in Coconut source)


class AlphaNum(_Letters):  #319 (line in Coconut source)
    """Digits and letters: 0a1A2b3B…"""  #320 (line in Coconut source)
    _letters = "".join((_coconut_op_U2b_U7c)(_DIGITS, ((_coconut_op_U2b_U7c)(_LOWER, _UPPER))))  #321 (line in Coconut source)


class Spaces(_Strings):  #324 (line in Coconut source)
    """Strs of spaces."""  #325 (line in Coconut source)
    _letter = Space  #326 (line in Coconut source)


class Lowers(_Strings):  #329 (line in Coconut source)
    """Strs of lowercase letters."""  #330 (line in Coconut source)
    _letter = Lower  #331 (line in Coconut source)


class Uppers(_Strings):  #334 (line in Coconut source)
    """Strs of uppercase letters."""  #335 (line in Coconut source)
    _letter = Upper  #336 (line in Coconut source)


class Alphas(_Strings):  #339 (line in Coconut source)
    """Strs of letters."""  #340 (line in Coconut source)
    _letter = Alpha  #341 (line in Coconut source)


class Letters(_Strings):  #344 (line in Coconut source)
    """Strs of letters, as Alphas."""  #345 (line in Coconut source)
    _letter = Letter  #346 (line in Coconut source)


class Digits(_Strings):  #349 (line in Coconut source)
    """Strs of digits."""  #350 (line in Coconut source)
    _letter = Digit  #351 (line in Coconut source)


class AlphaNums(_Strings):  #354 (line in Coconut source)
    """Strs of digits and letters."""  #355 (line in Coconut source)
    _letter = AlphaNum  #356 (line in Coconut source)


__all__ = [  #359 (line in Coconut source)
    "A",  #360 (line in Coconut source)
    "Alpha",  #361 (line in Coconut source)
    "AlphaNum",  #362 (line in Coconut source)
    "AlphaNums",  #363 (line in Coconut source)
    "Alphas",  #364 (line in Coconut source)
    "B",  #365 (line in Coconut source)
    "Bag",  #366 (line in Coconut source)
    "C",  #367 (line in Coconut source)
    "D",  #368 (line in Coconut source)
    "Digit",  #369 (line in Coconut source)
    "Digits",  #370 (line in Coconut source)
    "E",  #371 (line in Coconut source)
    "F",  #372 (line in Coconut source)
    "Int1",  #373 (line in Coconut source)
    "Int2",  #374 (line in Coconut source)
    "Int3",  #375 (line in Coconut source)
    "Int4",  #376 (line in Coconut source)
    "Letter",  #377 (line in Coconut source)
    "Letters",  #378 (line in Coconut source)
    "Lower",  #379 (line in Coconut source)
    "Lowers",  #380 (line in Coconut source)
    "Map",  #381 (line in Coconut source)
    "Nat",  #382 (line in Coconut source)
    "Nat1",  #383 (line in Coconut source)
    "Nat2",  #384 (line in Coconut source)
    "Nat3",  #385 (line in Coconut source)
    "Nat4",  #386 (line in Coconut source)
    "Nat5",  #387 (line in Coconut source)
    "Nat6",  #388 (line in Coconut source)
    "Nat7",  #389 (line in Coconut source)
    "NoDup",  #390 (line in Coconut source)
    "Set",  #391 (line in Coconut source)
    "Space",  #392 (line in Coconut source)
    "Spaces",  #393 (line in Coconut source)
    "Upper",  #394 (line in Coconut source)
    "Uppers",  #395 (line in Coconut source)
    "Word1",  #396 (line in Coconut source)
    "Word2",  #397 (line in Coconut source)
    "Word3",  #398 (line in Coconut source)
    "Word4",  #399 (line in Coconut source)
    "X",  #400 (line in Coconut source)
    "Xs"]  #401 (line in Coconut source)
