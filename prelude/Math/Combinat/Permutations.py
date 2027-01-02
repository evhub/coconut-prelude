#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8dd875c7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Math/Combinat/Permutations.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Permutations: permutations of the numbers from 1 to n.

    from prelude.Math.Combinat import numberOfCycles, permuteList, toPermutation
    p = toPermutation([2, 3, 1])
    p(1)                              # 2
    permuteList(p, "abc")             # "bca"
    numberOfCycles(p)                 # 1

p * q is the permutation that sends i to p(q(i)), which acts on a list from the
right as p does, and then q.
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



import bisect as _bisect  #14 (line in Coconut source)
import itertools as _itertools  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import rebuild  #18 (line in Coconut source)
from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.deriving import Ord  #19 (line in Coconut source)
from prelude.base.show import showParen  #20 (line in Coconut source)
from prelude.base.show import showsPrec  #20 (line in Coconut source)
from prelude.base.show import showString  #20 (line in Coconut source)
from prelude.base.types import error  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Math.Combinat.ASCII import ASCII  #22 (line in Coconut source)
from prelude.Math.Combinat.ASCII import asciiFromLines  #22 (line in Coconut source)
from prelude.Math.Combinat.ASCII import hCatWith  #22 (line in Coconut source)
from prelude.Math.Combinat.ASCII import HSepSpaces  #22 (line in Coconut source)
from prelude.Math.Combinat.ASCII import VTop  #22 (line in Coconut source)
from prelude.Math.Combinat.Classes import numberOfCycles  #25 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import factorial  #26 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import multinomial  #26 (line in Coconut source)
from prelude.Math.Combinat.Sign import paritySign  #27 (line in Coconut source)
from prelude.Math.Combinat.Sign import Sign  #27 (line in Coconut source)
from prelude.Math.Combinat.Sign import signValue  #27 (line in Coconut source)
from prelude.System.Random import randomR  #28 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    Images = _coconut.TypeAliasType("Images", 'T.Tuple[int, ...]')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    Images = _coconut_type_alias('Images', 'T.Tuple[int, ...]', _coconut.globals())  #31 (line in Coconut source)



if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_Permutation(_coconut.data_ops, _coconut.NamedTuple("Permutation", [("images", 'Images')])):  #35 (line in Coconut source)
        pass  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_data_fields_Permutation = _coconut.NamedTuple("Permutation", [("images", 'Images')])  #35 (line in Coconut source)
@deriving(Ord)  #34 (line in Coconut source)
class Permutation(_coconut_data_fields_Permutation):  #35 (line in Coconut source)
    """
    newtype Permutation = Permutation WordVec
    -- what 1, 2, … are sent to. toPermutation checks that it's a permutation
    """  #39 (line in Coconut source)

    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('images',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        images: Images  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (images,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

    @_coconut_tco  #41 (line in Coconut source)
    def __call__(self, i: int) -> int:  #41 (line in Coconut source)
        return _coconut_tail_call_of(lookupPermutation)(self, i)  #41 (line in Coconut source)


    @_coconut_tco  # type: ignore  #43 (line in Coconut source)
    def __mul__(self, other: Permutation) -> Permutation:  # type: ignore  #43 (line in Coconut source)
        return _coconut_tail_call_of(multiplyPermutation)(self, other)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __inverse__(self) -> Permutation:  #46 (line in Coconut source)
        return _coconut_tail_call_of(inversePermutation)(self)  #46 (line in Coconut source)

    @_coconut_tco  #47 (line in Coconut source)
    def __width__(self) -> int:  #47 (line in Coconut source)
        return _coconut_tail_call_of(permutationSize)(self)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __numberOfCycles__(self) -> int:  #49 (line in Coconut source)
        return _coconut_tail_call_of((numberOfCycles))(  #52 (line in Coconut source)
            (permutationToDisjointCycles)(self))  #51 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __ascii__(self) -> ASCII:  #55 (line in Coconut source)
        return _coconut_tail_call_of(twoLineNotation)(self)  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #58 (line in Coconut source)
            d > 10, _coconut_base_compose(showsPrec(11, list(self.images)), (showString("toPermutation "), 0, False)))  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('images',))  #58 (line in Coconut source)

@deriving(Ord)  #63 (line in Coconut source)
class DisjointCycles(_coconut.NamedTuple("DisjointCycles", [("cycles", 'T.Tuple[Images, ...]')])):  #64 (line in Coconut source)
    """
    newtype DisjointCycles = DisjointCycles [[Int]]
    -- each one sends its numbers to the next, and the last one to the first
    """  #68 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('cycles',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        cycles: T.Tuple[Images, ...]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cycles,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

    def __numberOfCycles__(self) -> int:  #69 (line in Coconut source)
        return len(self.cycles)  #69 (line in Coconut source)

    @_coconut_tco  #70 (line in Coconut source)
    def __ascii__(self) -> ASCII:  #70 (line in Coconut source)
        return _coconut_tail_call_of(asciiDisjointCycles)(self)  #70 (line in Coconut source)


    # Making them:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cycles',))  #70 (line in Coconut source)

def isPermutation(xs: _coconut.typing.Iterable[int]) -> bool:  #76 (line in Coconut source)
    """
    isPermutation :: [Int] -> Bool
    """  #79 (line in Coconut source)
    _coconut_where_found_0 = list(xs)  #81 (line in Coconut source)


    return sorted(_coconut_where_found_0) == list(range(1, len(_coconut_where_found_0) + 1))  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPermutation)  #76 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def maybePermutation(xs: _coconut.typing.Iterable[int]) -> Maybe[Permutation]:  #84 (line in Coconut source)
    """
    maybePermutation :: [Int] -> Maybe Permutation
    """  #87 (line in Coconut source)
    _coconut_where_images_0 = tuple(xs)  #89 (line in Coconut source)


    if isPermutation(_coconut_where_images_0):  #88 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Permutation(_coconut_where_images_0))  #88 (line in Coconut source)
    return nothing  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybePermutation)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def toPermutation(xs: _coconut.typing.Iterable[int]) -> Permutation:  #92 (line in Coconut source)
    """
    toPermutation :: [Int] -> Permutation
    """  #95 (line in Coconut source)
    _coconut_case_match_to_0 = maybePermutation(xs)  #96 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #97 (line in Coconut source)
        p = _coconut.unmatched  #97 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #97 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #97 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_0[0]  #97 (line in Coconut source)
            _coconut_case_match_check_0 = True  #97 (line in Coconut source)
    if _coconut_case_match_check_0:  #97 (line in Coconut source)
        p = _coconut_match_set_name_p  #97 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #97 (line in Coconut source)
        return p  #97 (line in Coconut source)
    return _coconut_tail_call_of(error)("toPermutation: not a permutation")  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPermutation)  #92 (line in Coconut source)


def fromPermutation(p: Permutation) -> Images:  #101 (line in Coconut source)
    """
    fromPermutation :: Permutation -> [Int]
    """  #104 (line in Coconut source)
    return p.images  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPermutation)  #101 (line in Coconut source)


def permutationSize(p: Permutation) -> int:  #108 (line in Coconut source)
    """
    permutationSize :: Permutation -> Int
    """  #111 (line in Coconut source)
    return len(p.images)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutationSize)  #108 (line in Coconut source)


def lookupPermutation(p: Permutation, i: int) -> int:  #115 (line in Coconut source)
    """
    lookupPermutation :: Permutation -> Int -> Int
    -- also p(i)
    """  #119 (line in Coconut source)
    if not 1 <= i <= len(p.images):  #120 (line in Coconut source)
        raise IndexError(f"lookupPermutation: {i} is not in the permutation")  #121 (line in Coconut source)
    return p.images[i - 1]  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupPermutation)  #115 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def identityPermutation(n: int) -> Permutation:  #125 (line in Coconut source)
    """
    identityPermutation :: Int -> Permutation
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(Permutation)(tuple(range(1, n + 1)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(identityPermutation)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def reversePermutation(n: int) -> Permutation:  #132 (line in Coconut source)
    """
    reversePermutation :: Int -> Permutation
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(Permutation)(tuple(range(n, 0, -1)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reversePermutation)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def cycleLeft(n: int) -> Permutation:  #139 (line in Coconut source)
    """
    cycleLeft :: Int -> Permutation
    -- which moves each element of a list to the left, and the first one to its end
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(Permutation)((*range(2, n + 1), 1)[:n])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycleLeft)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def cycleRight(n: int) -> Permutation:  #147 (line in Coconut source)
    """
    cycleRight :: Int -> Permutation
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(Permutation)((n, *range(1, n))[:n])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycleRight)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def transposition(n: int, pair: (_coconut.typing.Tuple[int, int])) -> Permutation:  #154 (line in Coconut source)
    """
    transposition :: Int -> (Int, Int) -> Permutation
    -- which swaps two numbers
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(transpositions)(n, [pair,])  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposition)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def adjacentTransposition(n: int, i: int) -> Permutation:  #162 (line in Coconut source)
    """
    adjacentTransposition :: Int -> Int -> Permutation
    -- which swaps i and i + 1
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(adjacentTranspositions)(n, [i,])  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacentTransposition)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def transpositions(n: int, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]) -> Permutation:  #170 (line in Coconut source)
    """
    transpositions :: Int -> [(Int, Int)] -> Permutation
    -- the product of these
    """  #174 (line in Coconut source)
    found = list(pairs)  #175 (line in Coconut source)
    if not all((1 <= i <= n for pair in found for i in pair)):  #176 (line in Coconut source)
        error("transposition: index out of range")  #177 (line in Coconut source)
    return _coconut_tail_call_of(Permutation)(  #178 (line in Coconut source)
        tuple(_swapped(range(1, n + 1), ((i - 1, j - 1) for i, j in found))))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpositions)  #170 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #183 (line in Coconut source)

def _swapped(xs: _coconut.typing.Iterable[_coconut_typevar_A_0], swaps: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]) -> T.List[_coconut_typevar_A_0]:  #183 (line in Coconut source)
    """A list in which the elements at some pairs of positions are swapped, one pair after another."""  #184 (line in Coconut source)
    items = list(xs)  #185 (line in Coconut source)
    consume(map(_coconut_partial(_swap, items), swaps))  #186 (line in Coconut source)
    return items  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swapped)  #183 (line in Coconut source)


def _swap(items: T.List[T.Any], pair: (_coconut.typing.Tuple[int, int])) -> None:  #190 (line in Coconut source)
    i, j = pair  #191 (line in Coconut source)
    items[i], items[j] = items[j], items[i]  # NOQA (it's _swapped's or _shuffled's own list)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap)  #190 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def adjacentTranspositions(n: int, swaps: _coconut.typing.Iterable[int]) -> Permutation:  #195 (line in Coconut source)
    """
    adjacentTranspositions :: Int -> [Int] -> Permutation
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(transpositions)(n, [(i, i + 1) for i in swaps])  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacentTranspositions)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def concatPermutations(p: Permutation, q: Permutation) -> Permutation:  #202 (line in Coconut source)
    """
    concatPermutations :: Permutation -> Permutation -> Permutation
    -- both next to each other
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(Permutation)((*p.images, *(i + permutationSize(p) for i in q.images)))  #207 (line in Coconut source)


# Testing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatPermutations)  #202 (line in Coconut source)


def isIdentityPermutation(p: Permutation) -> bool:  #213 (line in Coconut source)
    """
    isIdentityPermutation :: Permutation -> Bool
    """  #216 (line in Coconut source)
    return p == identityPermutation(permutationSize(p))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIdentityPermutation)  #213 (line in Coconut source)


def isReversePermutation(p: Permutation) -> bool:  #220 (line in Coconut source)
    """
    isReversePermutation :: Permutation -> Bool
    """  #223 (line in Coconut source)
    return p == reversePermutation(permutationSize(p))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isReversePermutation)  #220 (line in Coconut source)


def isCyclicPermutation(p: Permutation) -> bool:  #227 (line in Coconut source)
    """
    isCyclicPermutation :: Permutation -> Bool
    -- whether it's one cycle of all of its numbers
    """  #231 (line in Coconut source)
    return permutationSize(p) == 0 or len(_cycle(p.images, 1)) == permutationSize(p)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCyclicPermutation)  #227 (line in Coconut source)


def isEvenPermutation(p: Permutation) -> bool:  #235 (line in Coconut source)
    """
    isEvenPermutation :: Permutation -> Bool
    """  #238 (line in Coconut source)
    return sum((len(ring) - 1 for ring in permutationToDisjointCycles(p).cycles)) % 2 == 0  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEvenPermutation)  #235 (line in Coconut source)


def isOddPermutation(p: Permutation) -> bool:  #242 (line in Coconut source)
    """
    isOddPermutation :: Permutation -> Bool
    """  #245 (line in Coconut source)
    return not isEvenPermutation(p)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOddPermutation)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def signOfPermutation(p: Permutation) -> Sign:  #249 (line in Coconut source)
    """
    signOfPermutation :: Permutation -> Sign
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of((paritySign))(  #253 (line in Coconut source)
        (int)(  #256 (line in Coconut source)
        (isOddPermutation)(p)))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signOfPermutation)  #249 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def signValueOfPermutation(p: Permutation) -> int:  #261 (line in Coconut source)
    """
    signValueOfPermutation :: Num a => Permutation -> a
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of((signValue))(  #265 (line in Coconut source)
        (signOfPermutation)(p))  #267 (line in Coconut source)


# Cycles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signValueOfPermutation)  #261 (line in Coconut source)


def _cycle(images: Images, start: int) -> Images:  #275 (line in Coconut source)
    return ((tuple)(_coconut.itertools.chain.from_iterable(_coconut_func() for _coconut_func in  #277 (line in Coconut source)
        (lambda: (start,), lambda: takewhile((_coconut_complex_partial(_coconut.operator.ne, {1: start}, 2, ())), iterate(lambda i: images[i - 1], images[start - 1]))))))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cycle)  #275 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def permutationToDisjointCycles(p: Permutation) -> DisjointCycles:  #281 (line in Coconut source)
    """
    permutationToDisjointCycles :: Permutation -> DisjointCycles
    -- without those of only one number
    """  #285 (line in Coconut source)
    seen: T.Set[int] = set()  #286 (line in Coconut source)

    def cycle_from(start):  #288 (line in Coconut source)
        found = () if start in seen else _cycle(p.images, start)  #289 (line in Coconut source)
        seen.update(found)  # NOQA (only this function has it)  #290 (line in Coconut source)
        return found  #291 (line in Coconut source)


    return _coconut_tail_call_of(DisjointCycles)(tuple(  #293 (line in Coconut source)
        (ring  #294 (line in Coconut source)
        for ring in map(cycle_from, range(1, permutationSize(p) + 1))  #295 (line in Coconut source)
        if len(ring) > 1)))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutationToDisjointCycles)  #281 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def disjointCyclesToPermutation(n: int, cycles: DisjointCycles) -> Permutation:  #300 (line in Coconut source)
    """
    disjointCyclesToPermutation :: Int -> DisjointCycles -> Permutation
    """  #303 (line in Coconut source)
    _coconut_where_images_1 = {  #305 (line in Coconut source)
        i: after  #306 (line in Coconut source)
        for ring in cycles.cycles  #307 (line in Coconut source)
        for i, after in zip(ring, ring[1:] + ring[:1])}  #308 (line in Coconut source)


    return _coconut_tail_call_of(Permutation)(tuple((_coconut_where_images_1.get(i, i) for i in range(1, n + 1))))  #304 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointCyclesToPermutation)  #300 (line in Coconut source)


def fromDisjointCycles(cycles: DisjointCycles) -> T.Tuple[Images, ...]:  #312 (line in Coconut source)
    """
    fromDisjointCycles :: DisjointCycles -> [[Int]]
    """  #315 (line in Coconut source)
    return cycles.cycles  #316 (line in Coconut source)


# The group of them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDisjointCycles)  #312 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def multiplyPermutation(p: Permutation, q: Permutation) -> Permutation:  #322 (line in Coconut source)
    """
    multiplyPermutation :: Permutation -> Permutation -> Permutation
    -- also p * q
    """  #326 (line in Coconut source)
    if permutationSize(p) == permutationSize(q):  #329 (line in Coconut source)
        return _coconut_tail_call_of(Permutation)(tuple((p.images[i - 1] for i in q.images)))  #328 (line in Coconut source)
    return _coconut_tail_call_of(error)("multiplyPermutation: permutations of different sets")  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiplyPermutation)  #322 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def inversePermutation(p: Permutation) -> Permutation:  #334 (line in Coconut source)
    """
    inversePermutation :: Permutation -> Permutation
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(sortingPermutationAsc)(p.images)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inversePermutation)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def productOfPermutations(ps: _coconut.typing.Iterable[Permutation]) -> Permutation:  #341 (line in Coconut source)
    """
    productOfPermutations :: [Permutation] -> Permutation
    """  #344 (line in Coconut source)
    _coconut_where_found_1 = list(ps)  #348 (line in Coconut source)


    if _coconut_where_found_1:  #345 (line in Coconut source)
        return reduce(multiplyPermutation, _coconut_where_found_1)  #345 (line in Coconut source)
    return _coconut_tail_call_of(error)("productOfPermutations: empty list, we don't know size of the result")  #346 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(productOfPermutations)  #341 (line in Coconut source)


def productOfPermutations_(n: int, ps: _coconut.typing.Iterable[Permutation]) -> Permutation:  #351 (line in Coconut source)
    """
    productOfPermutations' :: Int -> [Permutation] -> Permutation
    -- of permutations of a size, which is the identity if there are none
    """  #355 (line in Coconut source)
    return reduce(multiplyPermutation, ps, identityPermutation(n))  #356 (line in Coconut source)


# Acting on lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productOfPermutations_)  #351 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #362 (line in Coconut source)

def _checked(name: str, p: Permutation, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #362 (line in Coconut source)
    items = list(xs)  #363 (line in Coconut source)
    if len(items) != permutationSize(p):  #364 (line in Coconut source)
        error(f"{name}: array bounds do not match")  #365 (line in Coconut source)
    return items  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #362 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def permuteListRight(p: Permutation, xs: _coconut.typing.Sequence[_coconut_typevar_A_2]) -> T.Any:  #369 (line in Coconut source)
    """
    permuteListRight :: Permutation -> [a] -> [a]
    -- whose ith element is the p(i)th one of xs. Permuting by p and then by q is the same as by
    -- p * q
    """  #374 (line in Coconut source)
    _coconut_where_items_0 = _checked("permuteListRight", p, xs)  #376 (line in Coconut source)


    return _coconut_tail_call_of((rebuild))(xs, [_coconut_where_items_0[i - 1] for i in p.images])  #375 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(permuteListRight)  #369 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #379 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def permuteListLeft(p: Permutation, xs: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> T.Any:  #379 (line in Coconut source)
    """
    permuteListLeft :: Permutation -> [a] -> [a]
    -- whose p(i)th element is the ith one of xs. Permuting by p and then by q is the same as by
    -- q * p
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(permuteListRight)(inversePermutation(p), xs)  #385 (line in Coconut source)


# permuteList :: Permutation -> [a] -> [a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(permuteListLeft)  #379 (line in Coconut source)


permuteList = permuteListRight  #389 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def _sorting(xs: _coconut.typing.Iterable[T.Any], descending: bool) -> Permutation:  #392 (line in Coconut source)
    _coconut_where_items_1 = list(xs)  #397 (line in Coconut source)


    return _coconut_tail_call_of(Permutation)(tuple(  #393 (line in Coconut source)
        # (Python's sort keeps the order of equal elements, also when it's reversed)
        (i + 1 for i in sorted(range(len(_coconut_where_items_1)), key=_coconut_partial(_coconut_iter_getitem, _coconut_where_items_1), reverse=descending))))  #395 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorting)  #392 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def sortingPermutationAsc(xs: _coconut.typing.Iterable[T.Any]) -> Permutation:  #400 (line in Coconut source)
    """
    sortingPermutationAsc :: Ord a => [a] -> Permutation
    -- the one that permuteList sorts a list with
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(_sorting)(xs, False)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortingPermutationAsc)  #400 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def sortingPermutationDesc(xs: _coconut.typing.Iterable[T.Any]) -> Permutation:  #408 (line in Coconut source)
    """
    sortingPermutationDesc :: Ord a => [a] -> Permutation
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(_sorting)(xs, True)  #412 (line in Coconut source)


# Inversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortingPermutationDesc)  #408 (line in Coconut source)


def inversions(p: Permutation) -> T.List[(_coconut.typing.Tuple[int, int])]:  #418 (line in Coconut source)
    """
    inversions :: Permutation -> [(Int, Int)]
    -- the pairs of positions whose numbers are in the wrong order
    """  #422 (line in Coconut source)
    return [  #423 (line in Coconut source)
        (i, j)  #424 (line in Coconut source)
        for (i, x), (j, y) in _itertools.combinations(enumerate(p.images, start=1), 2)  #425 (line in Coconut source)
        if x > y]  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inversions)  #418 (line in Coconut source)


def numberOfInversions(p: Permutation) -> int:  #430 (line in Coconut source)
    """
    numberOfInversions :: Permutation -> Int
    """  #433 (line in Coconut source)
    before: T.List[int] = []  #434 (line in Coconut source)
    return sum(_coconut.map(_coconut_partial(_greater_before, before), p.images))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numberOfInversions)  #430 (line in Coconut source)


def _greater_before(before: T.List[int], x: int) -> int:  #438 (line in Coconut source)
    """How many numbers in an ordered list are greater than one, which is put into it."""  #439 (line in Coconut source)
    place = _bisect.bisect(before, x)  #440 (line in Coconut source)
    before.insert(place, x)  # NOQA (it's numberOfInversions' own list)  #441 (line in Coconut source)
    return len(before) - 1 - place  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_greater_before)  #438 (line in Coconut source)


def bubbleSort(p: Permutation) -> T.List[int]:  #445 (line in Coconut source)
    """
    bubbleSort :: Permutation -> [Int]
    -- the adjacent transpositions, by their first number, whose product is p
    """  #449 (line in Coconut source)
    return reduce(  #450 (line in Coconut source)
        _bubble,  #451 (line in Coconut source)
        enumerate(p.images),  #452 (line in Coconut source)
        ([], identityPermutation(permutationSize(p)).images)  #453 (line in Coconut source)
        )[0]  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bubbleSort)  #445 (line in Coconut source)


@_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #457 (line in Coconut source)
def _bubble(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #457 (line in Coconut source)
    """Moves a number to the left to its position."""  #458 (line in Coconut source)
    if TYPE_CHECKING:  #457 (line in Coconut source)
        _coconut_match_set_name_swaps = _coconut.unmatched  #457 (line in Coconut source)
        _coconut_match_set_name_now = _coconut.unmatched  #457 (line in Coconut source)
        _coconut_match_set_name_to = _coconut.unmatched  #457 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #457 (line in Coconut source)
        swaps = _coconut.unmatched  #457 (line in Coconut source)
        now = _coconut.unmatched  #457 (line in Coconut source)
        to = _coconut.unmatched  #457 (line in Coconut source)
        x = _coconut.unmatched  #457 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #457 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #457 (line in Coconut source)
    if not (_coconut_match_args_len == 2):  #457 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _bubble((swaps, now), (to, x))', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)
    _coconut_match_temp_1 = _coconut_match_args[0]  #457 (line in Coconut source)
    _coconut_match_temp_2 = _coconut_match_args[1]  #457 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #457 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _bubble((swaps, now), (to, x))', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #457 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _bubble((swaps, now), (to, x))', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)
    _coconut_match_set_name_swaps = _coconut_match_temp_1[0]  #457 (line in Coconut source)
    _coconut_match_set_name_now = _coconut_match_temp_1[1]  #457 (line in Coconut source)
    _coconut_match_set_name_to = _coconut_match_temp_2[0]  #457 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_match_temp_2[1]  #457 (line in Coconut source)
    if _coconut_match_kwargs:  #457 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _bubble((swaps, now), (to, x))', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)
    swaps = _coconut_match_set_name_swaps  #457 (line in Coconut source)
    now = _coconut_match_set_name_now  #457 (line in Coconut source)
    to = _coconut_match_set_name_to  #457 (line in Coconut source)
    x = _coconut_match_set_name_x  #457 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #457 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _bubble((swaps, now), (to, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #457 (line in Coconut source)


    _coconut_where_at_0 = now.index(x)  #462 (line in Coconut source)


    return (  #459 (line in Coconut source)
        swaps + list(range(_coconut_where_at_0, to, -1)), (*now[:to], x, *now[to:_coconut_where_at_0], *now[_coconut_where_at_0 + 1:]))  #460 (line in Coconut source)

if TYPE_CHECKING:  #457 (line in Coconut source)
    @_coconut_match_signature(_bubble)  # type: ignore  #457 (line in Coconut source)
    def _bubble(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #457 (line in Coconut source)


def bubbleSort2(p: Permutation) -> T.List[(_coconut.typing.Tuple[int, int])]:  #465 (line in Coconut source)
    """
    bubbleSort2 :: Permutation -> [(Int, Int)]
    -- the same as pairs
    """  #469 (line in Coconut source)
    return [(i, i + 1) for i in bubbleSort(p)]  #470 (line in Coconut source)


# Pictures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bubbleSort2)  #465 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def genericTwoLineNotation(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]) -> ASCII:  #476 (line in Coconut source)
    """
    genericTwoLineNotation :: [(Int, Int)] -> ASCII
    """  #479 (line in Coconut source)
    _coconut_where_cells_0 = [(str(x), str(y)) for x, y in pairs]  #484 (line in Coconut source)


    return _coconut_tail_call_of(asciiFromLines)(  #480 (line in Coconut source)
        ("( " + "".join([row[i].rjust(max(_coconut.map(len, row))) + " " for row in _coconut_where_cells_0]) + ")"  #481 (line in Coconut source)
        for i in (0, 1)))  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericTwoLineNotation)  #476 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def twoLineNotation(p: Permutation) -> ASCII:  #487 (line in Coconut source)
    """
    twoLineNotation :: Permutation -> ASCII
    -- what each number is sent to below it
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of((genericTwoLineNotation))(enumerate(p.images, start=1))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(twoLineNotation)  #487 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def inverseTwoLineNotation(p: Permutation) -> ASCII:  #495 (line in Coconut source)
    """
    inverseTwoLineNotation :: Permutation -> ASCII
    -- the same, with the second line in order
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of((genericTwoLineNotation))(  #500 (line in Coconut source)
        (sorted)(  #502 (line in Coconut source)
        enumerate(p.images, start=1),  #501 (line in Coconut source)
        key=_coconut.operator.itemgetter((1))))  #502 (line in Coconut source)


# asciiPermutation :: Permutation -> ASCII
if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverseTwoLineNotation)  #495 (line in Coconut source)


asciiPermutation = twoLineNotation  #508 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def asciiDisjointCycles(cycles: DisjointCycles) -> ASCII:  #511 (line in Coconut source)
    """
    asciiDisjointCycles :: DisjointCycles -> ASCII
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(hCatWith)(  #515 (line in Coconut source)
        VTop(),  #516 (line in Coconut source)
        HSepSpaces(1), [  #517 (line in Coconut source)
            genericTwoLineNotation(zip(ring, ring[1:] + ring[:1]))  #519 (line in Coconut source)
            for ring in cycles.cycles])  #520 (line in Coconut source)


# Enumerating them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiDisjointCycles)  #511 (line in Coconut source)


def permutations(n: int) -> T.List[Permutation]:  #528 (line in Coconut source)
    """
    permutations :: Int -> [Permutation]
    -- all of those of a size, in order
    """  #532 (line in Coconut source)
    return (  #533 (line in Coconut source)
        (list)(  #537 (line in Coconut source)
        (map)(Permutation,  #536 (line in Coconut source)
        (_itertools.permutations)(  #535 (line in Coconut source)
        range(1, n + 1)))))  #534 (line in Coconut source)


# countPermutations :: Int -> Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #528 (line in Coconut source)


countPermutations = factorial  #542 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #545 (line in Coconut source)

@_coconut_tco  #549 (line in Coconut source)
def permuteMultiset(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> T.List[T.Tuple[_coconut_typevar_A_4, ...]]:  #545 (line in Coconut source)
    """
    permuteMultiset :: (Eq a, Ord a) => [a] -> [[a]]
    -- the different orders of things of which some can be equal
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(_arranged)(tuple(sorted(xs)))  # type: ignore  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permuteMultiset)  #545 (line in Coconut source)


def _arranged(items: T.Tuple[T.Any, ...]) -> T.List[T.Tuple[T.Any, ...]]:  #553 (line in Coconut source)
    return [  #554 (line in Coconut source)
        (x, *rest)  #555 (line in Coconut source)
        for i, x in enumerate(items)  #556 (line in Coconut source)
        if not i or items[i - 1] != x  #557 (line in Coconut source)
        for rest in _arranged(items[:i] + items[i + 1:])  #558 (line in Coconut source)
        ] if items else [(),]  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arranged)  #553 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def countPermuteMultiset(xs: _coconut.typing.Iterable[T.Any]) -> int:  #562 (line in Coconut source)
    """
    countPermuteMultiset :: (Eq a, Ord a) => [a] -> Integer
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(multinomial)((len(list(run)) for _, run in _itertools.groupby(sorted(xs))))  #566 (line in Coconut source)


# Random ones:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countPermuteMultiset)  #562 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def randomPermutation(n: int, g: T.Any) -> (_coconut.typing.Tuple[Permutation, T.Any]):  #572 (line in Coconut source)
    """
    randomPermutation :: RandomGen g => Int -> g -> (Permutation, g)
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of(_shuffled)(n, 0, g)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomPermutation)  #572 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def randomCyclicPermutation(n: int, g: T.Any) -> (_coconut.typing.Tuple[Permutation, T.Any]):  #579 (line in Coconut source)
    """
    randomCyclicPermutation :: RandomGen g => Int -> g -> (Permutation, g)
    -- a permutation that's one cycle
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of(_shuffled)(n, 1, g)  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomCyclicPermutation)  #579 (line in Coconut source)


def _shuffled(n: int, offset: int, g: T.Any) -> (_coconut.typing.Tuple[Permutation, T.Any]):  #587 (line in Coconut source)
    """
    Swaps each number, from the last, with one of those up to it, which is Durstenfeld's
    algorithm, or of those before it, which is Sattolo's.
    """  #591 (line in Coconut source)
    _coconut_where_found_2, _coconut_where_end_0 = reduce(_coconut_partial(_random_swap, offset), range(n - 1, 0, -1), ([], g))  #593 (line in Coconut source)


    return (Permutation(tuple(_swapped(range(1, n + 1), _coconut_where_found_2))), _coconut_where_end_0)  #592 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shuffled)  #587 (line in Coconut source)


@_coconut_match_params('2 offset, _coconut_match_arg_1, i')  #596 (line in Coconut source)
def _random_swap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #596 (line in Coconut source)
    if TYPE_CHECKING:  #596 (line in Coconut source)
        _coconut_match_set_name_offset = _coconut.unmatched  #596 (line in Coconut source)
        _coconut_match_set_name_swaps = _coconut.unmatched  #596 (line in Coconut source)
        _coconut_match_set_name_g = _coconut.unmatched  #596 (line in Coconut source)
        _coconut_match_set_name_i = _coconut.unmatched  #596 (line in Coconut source)
        offset = _coconut.unmatched  #596 (line in Coconut source)
        swaps = _coconut.unmatched  #596 (line in Coconut source)
        g = _coconut.unmatched  #596 (line in Coconut source)
        i = _coconut.unmatched  #596 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #596 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #596 (line in Coconut source)
    if not (_coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("offset" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("i" in _coconut_match_kwargs))):  #596 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _random_swap(offset, (swaps, g), i)', _coconut_match_args, _coconut_match_kwargs)  #596 (line in Coconut source)
    _coconut_match_set_name_offset = _coconut_match_args[0]  #596 (line in Coconut source)
    _coconut_match_temp_3 = _coconut_match_args[1]  #596 (line in Coconut source)
    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("i")  #596 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #596 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _random_swap(offset, (swaps, g), i)', _coconut_match_args, _coconut_match_kwargs)  #596 (line in Coconut source)
    _coconut_match_set_name_swaps = _coconut_match_temp_3[0]  #596 (line in Coconut source)
    _coconut_match_set_name_g = _coconut_match_temp_3[1]  #596 (line in Coconut source)
    _coconut_match_set_name_i = _coconut_match_temp_4  #596 (line in Coconut source)
    if _coconut_match_kwargs:  #596 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _random_swap(offset, (swaps, g), i)', _coconut_match_args, _coconut_match_kwargs)  #596 (line in Coconut source)
    offset = _coconut_match_set_name_offset  #596 (line in Coconut source)
    swaps = _coconut_match_set_name_swaps  #596 (line in Coconut source)
    g = _coconut_match_set_name_g  #596 (line in Coconut source)
    i = _coconut_match_set_name_i  #596 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #596 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _random_swap(offset, (swaps, g), i)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #596 (line in Coconut source)

    _coconut_where_j_0, _coconut_where_rest_0 = randomR((0, i - offset), g)  #598 (line in Coconut source)


    return (swaps + [(_coconut_where_j_0, i),], _coconut_where_rest_0)  #597 (line in Coconut source)

if TYPE_CHECKING:  #596 (line in Coconut source)
    @_coconut_match_signature(_random_swap)  # type: ignore  #596 (line in Coconut source)
    def _random_swap(offset: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /, i: _coconut.typing.Any): ...  #596 (line in Coconut source)


__all__ = [  #601 (line in Coconut source)
    "Permutation",  #602 (line in Coconut source)
    "DisjointCycles",  #603 (line in Coconut source)
    "isPermutation",  #604 (line in Coconut source)
    "maybePermutation",  #605 (line in Coconut source)
    "toPermutation",  #606 (line in Coconut source)
    "fromPermutation",  #607 (line in Coconut source)
    "permutationSize",  #608 (line in Coconut source)
    "lookupPermutation",  #609 (line in Coconut source)
    "identityPermutation",  #610 (line in Coconut source)
    "reversePermutation",  #611 (line in Coconut source)
    "cycleLeft",  #612 (line in Coconut source)
    "cycleRight",  #613 (line in Coconut source)
    "transposition",  #614 (line in Coconut source)
    "adjacentTransposition",  #615 (line in Coconut source)
    "transpositions",  #616 (line in Coconut source)
    "adjacentTranspositions",  #617 (line in Coconut source)
    "concatPermutations",  #618 (line in Coconut source)
    "isIdentityPermutation",  #619 (line in Coconut source)
    "isReversePermutation",  #620 (line in Coconut source)
    "isCyclicPermutation",  #621 (line in Coconut source)
    "isEvenPermutation",  #622 (line in Coconut source)
    "isOddPermutation",  #623 (line in Coconut source)
    "signOfPermutation",  #624 (line in Coconut source)
    "signValueOfPermutation",  #625 (line in Coconut source)
    "numberOfCycles",  #626 (line in Coconut source)
    "permutationToDisjointCycles",  #627 (line in Coconut source)
    "disjointCyclesToPermutation",  #628 (line in Coconut source)
    "fromDisjointCycles",  #629 (line in Coconut source)
    "multiplyPermutation",  #630 (line in Coconut source)
    "inversePermutation",  #631 (line in Coconut source)
    "productOfPermutations",  #632 (line in Coconut source)
    "productOfPermutations_",  #633 (line in Coconut source)
    "permuteList",  #634 (line in Coconut source)
    "permuteListRight",  #635 (line in Coconut source)
    "permuteListLeft",  #636 (line in Coconut source)
    "sortingPermutationAsc",  #637 (line in Coconut source)
    "sortingPermutationDesc",  #638 (line in Coconut source)
    "inversions",  #639 (line in Coconut source)
    "numberOfInversions",  #640 (line in Coconut source)
    "bubbleSort",  #641 (line in Coconut source)
    "bubbleSort2",  #642 (line in Coconut source)
    "genericTwoLineNotation",  #643 (line in Coconut source)
    "twoLineNotation",  #644 (line in Coconut source)
    "inverseTwoLineNotation",  #645 (line in Coconut source)
    "asciiPermutation",  #646 (line in Coconut source)
    "asciiDisjointCycles",  #647 (line in Coconut source)
    "permutations",  #648 (line in Coconut source)
    "countPermutations",  #649 (line in Coconut source)
    "permuteMultiset",  #650 (line in Coconut source)
    "countPermuteMultiset",  #651 (line in Coconut source)
    "randomPermutation",  #652 (line in Coconut source)
    "randomCyclicPermutation"]  #653 (line in Coconut source)
