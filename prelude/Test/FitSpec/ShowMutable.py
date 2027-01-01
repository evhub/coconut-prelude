#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x74a7b0f4

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/FitSpec/ShowMutable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.FitSpec.ShowMutable: how mutants differ from what they're made from, as
Haskell's code for them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.Data.Express.Utils import isFunTy  #11 (line in Coconut source)
from prelude.Data.Express.Utils import typeFromRep  #11 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #12 (line in Coconut source)
from prelude.Test.FitSpec.Mutable import applied  #13 (line in Coconut source)
from prelude.Test.FitSpec.Mutable import argumentTypes  #13 (line in Coconut source)
from prelude.Test.FitSpec.Mutable import finalType  #13 (line in Coconut source)
from prelude.Test.FitSpec.Mutable import Mutant  #13 (line in Coconut source)
from prelude.Test.FitSpec.Mutable import typeOfValue  #13 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import beside  #20 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import showTuple  #20 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import table  #20 (line in Coconut source)
from prelude.Test.LeanCheck.Core import list_  #21 (line in Coconut source)
from prelude.Test.LeanCheck.Error import errorToNothing  #22 (line in Coconut source)


class _coconut_union_MutantS(_coconut.union_base):  #25 (line in Coconut source)
    """
    data MutantS = Unmutated String | Atom String | Tuple [MutantS] | Function [([String],MutantS)]
    -- what a mutant is, next to the original; a function is the arguments
    --  that it's different for, as they're shown, with its results
    """  #30 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unmutated], _coconut.typing.Type[Atom], _coconut.typing.Type[Tuple], _coconut.typing.Type[Function]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MutantS]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('Unmutated', 'Atom', 'Tuple', 'Function')  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_MutantS = _coconut.class_named(_coconut_py_str('MutantS'))(_coconut_union_MutantS)  #25 (line in Coconut source)
class Unmutated(_coconut_union_MutantS, _coconut.NamedTuple("Unmutated", [("shown", 'str')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('shown',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        shown: str  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shown,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shown',))  #31 (line in Coconut source)
class Atom(_coconut_union_MutantS, _coconut.NamedTuple("Atom", [("shown", 'str')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('shown',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        shown: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shown,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shown',))  #32 (line in Coconut source)
class Tuple(_coconut_union_MutantS, _coconut.NamedTuple("Tuple", [("parts", '_coconut.typing.Sequence[MutantS]')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('parts',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        parts: _coconut.typing.Sequence[MutantS]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #33 (line in Coconut source)
class Function(_coconut_union_MutantS, _coconut.NamedTuple("Function", [("bindings", '_coconut.typing.Sequence[T.Any]')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('bindings',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        bindings: _coconut.typing.Sequence[T.Any]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bindings,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bindings',))  #34 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    MutantS: _coconut.typing.TypeAlias = Unmutated | Atom | Tuple | Function  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_MutantS.__union_variants__ = (Unmutated, Atom, Tuple, Function)  #25 (line in Coconut source)
    _coconut_union_MutantS.__union__ = _coconut_union_MutantS  #25 (line in Coconut source)
    MutantS = _coconut_union_MutantS  #25 (line in Coconut source)

def mutantSEq(x: T.Any, new: T.Any) -> MutantS:  #37 (line in Coconut source)
    """
    mutantSEq :: (Eq a, Show a) => a -> a -> MutantS
    """  #40 (line in Coconut source)
    return Unmutated(show(x)) if x == new else Atom(show(new))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mutantSEq)  #37 (line in Coconut source)


def mutantSTuple(parts: _coconut.typing.Sequence[MutantS]) -> MutantS:  #44 (line in Coconut source)
    """
    mutantSTuple :: [MutantS] -> MutantS
    """  #47 (line in Coconut source)
    return Tuple(parts)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mutantSTuple)  #44 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def mutantS(x: T.Any, new: T.Any, tp: T.Any=None) -> MutantS:  #51 (line in Coconut source)
    """
    mutantS :: ShowMutable a => a -> a -> MutantS
    -- a type of its own can define __mutantS__, which gets the mutant
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(_mutantS)(x, new, typeOfValue(x, tp))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mutantS)  #51 (line in Coconut source)


if TYPE_CHECKING:  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def _mutantS(x: T.Any, new: T.Any, t: TypeRep) -> MutantS:  #59 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_x_0 = x  #61 (line in Coconut source)
        _coconut_case_new_0 = new  #61 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__mutantS__"):  #61 (line in Coconut source)
            return method(_coconut_case_x_0, "__mutantS__")(_coconut_case_new_0)  #61 (line in Coconut source)
        func = _coconut_sentinel  #62 (line in Coconut source)
        _coconut_case_new_1 = new  #62 (line in Coconut source)
        if isFunTy(t):  #62 (line in Coconut source)
            return _nested([  #62 (line in Coconut source)
                    (args, found.x)  #64 (line in Coconut source)
                    for args, y in _different(func, _coconut_case_new_1, argumentTypes(t))  #65 (line in Coconut source)
                    for found in [_mutant_at(func, args, y, finalType(t)),] if  #66 (line in Coconut source)
                    (isinstance)(found, Just) and not isUnmutated(found.x)])  #67 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #70 (line in Coconut source)
            xs = types = _coconut_sentinel  #70 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #70 (line in Coconut source)
            _coconut_case_new_2 = new  #70 (line in Coconut source)
            if types:  #70 (line in Coconut source)
                return Tuple([_mutantS(x, y, t) for x, y, t in zip(xs, _coconut_case_new_2, types)])  #71 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #72 (line in Coconut source)
        return mutantSEq(_coconut_case_x_1, new)  #72 (line in Coconut source)


else:  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    @_coconut_match_params('0 x, new, t', {"x": 'T.Any', "new": 'T.Any', "t": 'TypeRep', "return": 'MutantS'})  #59 (line in Coconut source)
    def _mutantS(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #59 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("new" not in _coconut_match_kwargs):  #61 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_args[1]  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)
                new = _coconut_match_set_name_new  #61 (line in Coconut source)
                if (defines)(x, "__mutantS__"):  #61 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mutantS__"))(new)  #61 (line in Coconut source)
                else:  #61 (line in Coconut source)
                    _coconut_match_check_0 = False  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #62 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #62 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #62 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #62 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_1  #62 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_2  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                func = _coconut_match_set_name_func  #62 (line in Coconut source)
                new = _coconut_match_set_name_new  #62 (line in Coconut source)
                t = _coconut_match_set_name_t  #62 (line in Coconut source)
                if isFunTy(t):  #62 (line in Coconut source)

                    return _coconut_tail_call_of(_nested)([  #62 (line in Coconut source)
                            (args, found.x)  #64 (line in Coconut source)
                            for args, y in _different(func, new, argumentTypes(t))  #65 (line in Coconut source)
                            for found in [_mutant_at(func, args, y, finalType(t)),] if  #66 (line in Coconut source)
                            (isinstance)(found, Just) and not isUnmutated(found.x)])  #67 (line in Coconut source)
                else:  #62 (line in Coconut source)
                    _coconut_match_check_0 = False  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("xs" not in _coconut_match_kwargs) and ("new" not in _coconut_match_kwargs):  #70 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #70 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_args[1]  #70 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep)):  #70 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_4[0] == tuple):  #70 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_4[1]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #70 (line in Coconut source)
                        _coconut_match_check_0 = None  #70 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, TypeRep, 'TypeRep', 2, ())  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #70 (line in Coconut source)
                new = _coconut_match_set_name_new  #70 (line in Coconut source)
                types = _coconut_match_set_name_types  #70 (line in Coconut source)
                if types:  #70 (line in Coconut source)

                    return Tuple([_mutantS(x, y, t) for x, y, t in zip(xs, new, types)])  #71 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut_match_check_0 = False  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("new" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #72 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_args[1]  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)
                new = _coconut_match_set_name_new  #72 (line in Coconut source)

                return _coconut_tail_call_of(mutantSEq)(x, new)  #72 (line in Coconut source)



        if not _coconut_match_check_0:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mutantS', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #59 (line in Coconut source)




@_coconut_tco  #75 (line in Coconut source)
def _mutant_at(  #75 (line in Coconut source)
    func: T.Any,  #76 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #77 (line in Coconut source)
    y: _coconut.typing.Callable[[], T.Any],  #78 (line in Coconut source)
    result: TypeRep  #79 (line in Coconut source)
    ) -> Maybe[MutantS]:  #80 (line in Coconut source)
    """What a function's result is, next to the original, unless one of them fails."""  #81 (line in Coconut source)
    return _coconut_tail_call_of(errorToNothing)(lambda: _mutantS(applied(func, args), y(), result))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mutant_at)  #75 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    def _different(func: T.Any, new: T.Any, arguments: _coconut.typing.Sequence[TypeRep]) -> T.Iterator[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], _coconut.typing.Callable[[], T.Any]])]:  #85 (line in Coconut source)
        """Where a function might differ from another one, and what gives its result there."""  #85 (line in Coconut source)

        _coconut_case_item_1 = new  #92 (line in Coconut source)
        if _coconut.bool():  #92 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Mutant)  #92 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Mutant)(_coconut_case_item_1))[0]  #92 (line in Coconut source)
            changes = _coconut.data_fields_tuple(_coconut.fields_of(Mutant)(_coconut_case_item_1))[2]  #92 (line in Coconut source)
            return ((args, const(y)) for args, y in changes)  #93 (line in Coconut source)
        _coconut_where_most_0 = 200 if len(arguments) < 3 else 30 if len(arguments) == 3 else 10  #101 (line in Coconut source)


        return (  #95 (line in Coconut source)
            (args, _coconut_partial(applied, new, args))  #96 (line in Coconut source)
            for args in cartesian_product(  #97 (line in Coconut source)
                *(_coconut_iter_getitem(list_(typeFromRep(t)), _coconut.slice(None, _coconut_where_most_0)) for t in arguments)))  #98 (line in Coconut source)

else:  #85 (line in Coconut source)
    @_coconut_match_params('0 func, new, arguments', {"func": 'T.Any', "new": 'T.Any', "arguments": '_coconut.typing.Sequence[TypeRep]', "return": 'T.Iterator[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], _coconut.typing.Callable[[], T.Any]])]'})  #85 (line in Coconut source)
    def _different(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """Where a function might differ from another one, and what gives its result there."""  #85 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not _coconut_match_check_1:  #92 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #92 (line in Coconut source)
                func = _coconut_match_set_name_func  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Mutant if TYPE_CHECKING or _coconut_type(Mutant) is _coconut_type else _coconut_checkable(Mutant)):  #92 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Mutant, 'Mutant', 3, data=False)  #92 (line in Coconut source)
                    if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[0] == func):  #92 (line in Coconut source)
                        _coconut_match_set_name_changes = _coconut_match_temp_6[2]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                func = _coconut_match_set_name_func  #92 (line in Coconut source)
                changes = _coconut_match_set_name_changes  #92 (line in Coconut source)

                return ((args, const(y)) for args, y in changes)  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("arguments" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #95 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("arguments")  #95 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_7  #95 (line in Coconut source)
                _coconut_match_set_name_arguments = _coconut_match_temp_8  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                new = _coconut_match_set_name_new  #95 (line in Coconut source)
                arguments = _coconut_match_set_name_arguments  #95 (line in Coconut source)

                _coconut_where_most_0 = 200 if len(arguments) < 3 else 30 if len(arguments) == 3 else 10  #101 (line in Coconut source)


                return ((args, _coconut_partial(applied, new, args))  #96 (line in Coconut source)
                    for args in cartesian_product(  #97 (line in Coconut source)
                        *(_coconut_iter_getitem(list_(typeFromRep(t)), _coconut.slice(None, _coconut_where_most_0)) for t in arguments)))  #98 (line in Coconut source)


        if _coconut_match_check_1 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _different', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




if TYPE_CHECKING:  #104 (line in Coconut source)
    def _nested(found: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], MutantS])]) -> MutantS:  #104 (line in Coconut source)
        """A function of one argument after another."""  #104 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #107 (line in Coconut source)
        _coconut_case_item_3 = found  #107 (line in Coconut source)
        if _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_found_0 = _coconut_sentinel  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #107 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #107 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #107 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #107 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #107 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #107 (line in Coconut source)
            return Function([([show(args[0]),], result) for args, result in _coconut_case_found_0[:10]])  #108 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(show(args[0])) for [args, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #113 (line in Coconut source)
        else:  #109 (line in Coconut source)
            @_coconut_tco  #109 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut.unmatched  #109 (line in Coconut source)
                    args = _coconut.unmatched  #109 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((args, _))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #109 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((args, _))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_9[0]  #109 (line in Coconut source)
                if _coconut_match_kwargs:  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((args, _))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                args = _coconut_match_set_name_args  #109 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((args, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                return _coconut_tail_call_of(show)(args[0])  #113 (line in Coconut source)

        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((args[1:], result)) for [args, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #115 (line in Coconut source)
        else:  #109 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut.unmatched  #109 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut.unmatched  #109 (line in Coconut source)
                    args = _coconut.unmatched  #115 (line in Coconut source)
                    result = _coconut.unmatched  #115 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((args, result))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #109 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((args, result))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10[0]  #109 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_10[1]  #109 (line in Coconut source)
                if _coconut_match_kwargs:  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((args, result))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                args = _coconut_match_set_name_args  #109 (line in Coconut source)
                result = _coconut_match_set_name_result  #109 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((args, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                return (args[1:], result)  #115 (line in Coconut source)

        return Function([  #109 (line in Coconut source)
                ([shown,], _nested(rest))  #111 (line in Coconut source)
                for shown, rest in collectby(  #112 (line in Coconut source)
                    (((lambda _coconut_lambda_arg_0: ([(show(args[0])) for [args, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #113 (line in Coconut source)
                    found,  #114 (line in Coconut source)
                    value_func=(((lambda _coconut_lambda_arg_0: ([((args[1:], result)) for [args, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #115 (line in Coconut source)
                ).items()  #116 (line in Coconut source)
            ][:10])  #117 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_match_params('0 found', {"found": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], MutantS])]', "return": 'MutantS'})  #104 (line in Coconut source)
    def _nested(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """A function of one argument after another."""  #104 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #104 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_2:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #107 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_11) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0)):  #107 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_11  #107 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_11), _coconut_match_temp_11)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_11) is not _coconut.list else _coconut_match_temp_11  #107 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_12) >= 1:  #107 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[0]  #107 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #107 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13[0]  #107 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 1):  #107 (line in Coconut source)
                                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                    _coconut_match_check_2 = True  #107 (line in Coconut source)
            if _coconut_match_check_2:  #107 (line in Coconut source)
                found = _coconut_match_set_name_found  #107 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #107 (line in Coconut source)
                    found, = _coconut_match_iterators_0.finish((0,), found)  #107 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #107 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([((_,), _), *_] as found)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)

                return Function([([show(args[0]),], result) for args, result in found[:10]])  #108 (line in Coconut source)

        if not _coconut_match_check_2:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #109 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_15  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                found = _coconut_match_set_name_found  #109 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #109 (line in Coconut source)
                    found, = _coconut_match_iterators_0.finish((0,), found)  #109 (line in Coconut source)

                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(show(args[0])) for [args, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #113 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    @_coconut_tco  #109 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                        if TYPE_CHECKING:  #109 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut.unmatched  #109 (line in Coconut source)
                            args = _coconut.unmatched  #109 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #109 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((args, _))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #109 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #109 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((args, _))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_9[0]  #109 (line in Coconut source)
                        if _coconut_match_kwargs:  #109 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((args, _))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                        args = _coconut_match_set_name_args  #109 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #109 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((args, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                        return _coconut_tail_call_of(show)(args[0])  #113 (line in Coconut source)

                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((args[1:], result)) for [args, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #115 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                        if TYPE_CHECKING:  #109 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut.unmatched  #109 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut.unmatched  #109 (line in Coconut source)
                            args = _coconut.unmatched  #115 (line in Coconut source)
                            result = _coconut.unmatched  #115 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #109 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((args, result))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[0]  #109 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #109 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((args, result))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_10[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_10[1]  #109 (line in Coconut source)
                        if _coconut_match_kwargs:  #109 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((args, result))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                        args = _coconut_match_set_name_args  #109 (line in Coconut source)
                        result = _coconut_match_set_name_result  #109 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #109 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((args, result))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                        return (args[1:], result)  #115 (line in Coconut source)

                return Function([  #109 (line in Coconut source)
                        ([shown,], _nested(rest))  #111 (line in Coconut source)
                        for shown, rest in collectby(  #112 (line in Coconut source)
                            (((lambda _coconut_lambda_arg_0: ([(show(args[0])) for [args, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #113 (line in Coconut source)
                            found,  #114 (line in Coconut source)
                            value_func=(((lambda _coconut_lambda_arg_0: ([((args[1:], result)) for [args, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #115 (line in Coconut source)
                        ).items()  #116 (line in Coconut source)
                    ][:10])  #117 (line in Coconut source)



        if _coconut_match_check_2 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nested', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




if TYPE_CHECKING:  #121 (line in Coconut source)
    def isUnmutated(m: MutantS) -> bool:  #121 (line in Coconut source)
        """
    isUnmutated :: MutantS -> Bool
    """  #121 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #121 (line in Coconut source)
            if _coconut.isinstance(m, Unmutated) or _coconut.isinstance(m, Atom) or _coconut.isinstance(m, Tuple) or _coconut.isinstance(m, Function):  #121 (line in Coconut source)
                pass  #121 (line in Coconut source)
            else:  #121 (line in Coconut source)
                _coconut.match_must_be_total(m)  #121 (line in Coconut source)
        if _coconut.isinstance(m, Unmutated):  #126 (line in Coconut source)
            return True  #126 (line in Coconut source)
        if _coconut.isinstance(m, Atom):  #127 (line in Coconut source)
            return False  #127 (line in Coconut source)
        if _coconut.isinstance(m, Tuple):  #128 (line in Coconut source)
            parts = m.parts  #128 (line in Coconut source)
            return all(map(isUnmutated, parts))  #128 (line in Coconut source)
        if _coconut.isinstance(m, Function):  #129 (line in Coconut source)
            bindings = m.bindings  #129 (line in Coconut source)
            return all((isUnmutated(result) for _, result in bindings))  #129 (line in Coconut source)


        raise _coconut.NotImplementedError  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    @_coconut_match_params('1 m', {"m": 'MutantS', "return": 'bool'})  #121 (line in Coconut source)
    def isUnmutated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """
    isUnmutated :: MutantS -> Bool
    """  #121 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        if not _coconut_match_check_3:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Unmutated):  #126 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Unmutated and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, Unmutated, 'Unmutated', 1)  #126 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)

                return True  #126 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Atom):  #127 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Atom and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Atom, 'Atom', 1)  #127 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_3 = True  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)

                return False  #127 (line in Coconut source)

        if not _coconut_match_check_3:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Tuple):  #128 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Tuple and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, Tuple, 'Tuple', 1)  #128 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_21[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_3 = True  #128 (line in Coconut source)
            if _coconut_match_check_3:  #128 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #128 (line in Coconut source)

                return all(map(isUnmutated, parts))  #128 (line in Coconut source)

        if not _coconut_match_check_3:  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Function):  #129 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Function and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Function, 'Function', 1)  #129 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_bindings = _coconut_match_temp_23[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_3 = True  #129 (line in Coconut source)
            if _coconut_match_check_3:  #129 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #129 (line in Coconut source)

                return all((isUnmutated(result) for _, result in bindings))  #129 (line in Coconut source)



        if _coconut_match_check_3 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isUnmutated', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




if TYPE_CHECKING:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    def flatten(m: MutantS) -> MutantS:  #132 (line in Coconut source)
        """
    flatten :: MutantS -> MutantS
    -- functions of several arguments instead of ones that give functions
    """  #132 (line in Coconut source)

        if _coconut.isinstance(m, Tuple):  #138 (line in Coconut source)
            parts = m.parts  #138 (line in Coconut source)
            return Tuple([*map(flatten, parts),])  #138 (line in Coconut source)
        if _coconut.isinstance(m, Function) and _coconut.isinstance(m.bindings, _coconut.abc.Sequence) and not _coconut.isinstance(m.bindings, (_coconut.str, _coconut.bytes)) and _coconut.len(m.bindings) == 1 and _coconut.bool():  #139 (line in Coconut source)
            _coconut_case_item_6 = m.bindings[0]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #139 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #139 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #139 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 0  #139 (line in Coconut source)
            _coconut_case_result_0 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            return flatten(_coconut_case_result_0)  #139 (line in Coconut source)
        if _coconut.isinstance(m, Function):  #140 (line in Coconut source)
            bindings = m.bindings  #140 (line in Coconut source)
            _coconut_where_flat_0: _coconut.typing.Sequence[T.Any] = [  #149 (line in Coconut source)
                (args, flatten(result)) for args, result in T.cast(T.Any, bindings)]  #150 (line in Coconut source)
            return (Function([  #141 (line in Coconut source)
                        ([*args, *more], result)  #143 (line in Coconut source)
                        for args, inside in _coconut_where_flat_0 for more, result in inside.bindings  #144 (line in Coconut source)
                    ][:10]  #145 (line in Coconut source)
                ) if all(((_coconut.isinstance)(inside, Function) for _, inside in _coconut_where_flat_0))  #146 (line in Coconut source)
                else Function(_coconut_where_flat_0))  #147 (line in Coconut source)

        return m  #152 (line in Coconut source)


# Names:


else:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'MutantS', "return": 'MutantS'})  #132 (line in Coconut source)
    def flatten(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)
        """
    flatten :: MutantS -> MutantS
    -- functions of several arguments instead of ones that give functions
    """  #132 (line in Coconut source)
        while True:  #132 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #132 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
            if not _coconut_match_check_4:  #138 (line in Coconut source)
                if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Tuple):  #138 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Tuple and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Tuple, 'Tuple', 1)  #138 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #138 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_25[0]  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_4 = True  #138 (line in Coconut source)
                if _coconut_match_check_4:  #138 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #138 (line in Coconut source)

                    return Tuple([*map(flatten, parts),])  #138 (line in Coconut source)

            if not _coconut_match_check_4:  #139 (line in Coconut source)
                if not TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Function)) if _coconut_match_args_len == 1 else False  #139 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #139 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[0]  #139 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, Function)):  #139 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Function and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Function, 'Function', 1)  #139 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #139 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut_match_temp_27[0]  #139 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 1):  #139 (line in Coconut source)
                                    _coconut_match_temp_29 = _coconut_match_temp_28[0]  #139 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 2):  #139 (line in Coconut source)
                                        _coconut_match_temp_30 = _coconut_match_temp_29[0]  #139 (line in Coconut source)
                                        _coconut_match_set_name_result = _coconut_match_temp_29[1]  #139 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 0):  #139 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                                _coconut_match_check_4 = True  #139 (line in Coconut source)
                    if _coconut_match_check_4:  #139 (line in Coconut source)
                        result = _coconut_match_set_name_result  #139 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #139 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Function([([], result)]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #139 (line in Coconut source)

                        try:  #139 (line in Coconut source)
                            _coconut_tre_check_0 = flatten is _coconut_recursive_func_0  #139 (line in Coconut source)
                        except _coconut.NameError:  #139 (line in Coconut source)
                            _coconut_tre_check_0 = False  #139 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #139 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (result,), {}  #139 (line in Coconut source)
                            continue  #139 (line in Coconut source)
                        else:  #139 (line in Coconut source)
                            return _coconut_tail_call_of(flatten)(result)  #139 (line in Coconut source)


            if not _coconut_match_check_4:  #140 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #141 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_args[0]  #140 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, Function)):  #140 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Function and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, Function, 'Function', 1)  #140 (line in Coconut source)
                            if _coconut_match_temp_32 is not None:  #140 (line in Coconut source)
                                _coconut_match_set_name_bindings = _coconut_match_temp_32[0]  #140 (line in Coconut source)
                                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                    _coconut_match_check_4 = True  #140 (line in Coconut source)
                    if _coconut_match_check_4:  #140 (line in Coconut source)
                        bindings = _coconut_match_set_name_bindings  #140 (line in Coconut source)

                        _coconut_where_flat_0: _coconut.typing.Sequence[T.Any] = [  #149 (line in Coconut source)
                            (args, flatten(result)) for args, result in T.cast(T.Any, bindings)]  #150 (line in Coconut source)
                        return (Function([  #141 (line in Coconut source)
                                    ([*args, *more], result)  #143 (line in Coconut source)
                                    for args, inside in _coconut_where_flat_0 for more, result in inside.bindings  #144 (line in Coconut source)
                                ][:10]  #145 (line in Coconut source)
                            ) if all(((_coconut.isinstance)(inside, Function) for _, inside in _coconut_where_flat_0))  #146 (line in Coconut source)
                            else Function(_coconut_where_flat_0))  #147 (line in Coconut source)


            if not _coconut_match_check_4:  #152 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #152 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_33  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_4 = True  #152 (line in Coconut source)
                if _coconut_match_check_4:  #152 (line in Coconut source)
                    m = _coconut_match_set_name_m  #152 (line in Coconut source)

                    return m  #152 (line in Coconut source)






            if _coconut_match_check_4 is False:  #132 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def \\flatten', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)
            return None  #132 (line in Coconut source)

    _coconut_recursive_func_0 = flatten  #132 (line in Coconut source)



def _with_primes(names: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #158 (line in Coconut source)
    return [name + "'" * n for n in range(10) for name in names]  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_primes)  #158 (line in Coconut source)


_FUNCTIONS: _coconut.typing.Sequence[str] = _with_primes(["f", "g", "h"])  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)

_DEFAULTS: _coconut.typing.Sequence[str] = ["f", *_with_primes(["x", "y", "z", "w"])]  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


def _or_usual(names: _coconut.typing.Sequence[str], usual: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #168 (line in Coconut source)
    return [*names, *usual[len(names):]]  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_usual)  #168 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    def _names_in(words: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #171 (line in Coconut source)
        """The names of a function and its arguments in something like "f x y" or "x + y"."""  #171 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #174 (line in Coconut source)
        _coconut_case_item_8 = words  #174 (line in Coconut source)
        if _coconut.bool():  #174 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #174 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 3  #174 (line in Coconut source)
            x = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            op = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            y = _coconut_case_item_8[2]  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            if _is_infix(op):  #174 (line in Coconut source)
                return [op, x, y]  #174 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #175 (line in Coconut source)
        if _coconut.isinstance(words, _coconut.abc.Sequence) and not _coconut.isinstance(words, (_coconut.str, _coconut.bytes)) and _coconut.len(words) == 0:  #175 (line in Coconut source)
            return _DEFAULTS  #175 (line in Coconut source)
        return words  #176 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_match_params('0 words', {"words": '_coconut.typing.Sequence[str]', "return": '_coconut.typing.Sequence[str]'})  #171 (line in Coconut source)
    def _names_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """The names of a function and its arguments in something like "f x y" or "x + y"."""  #171 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not _coconut_match_check_5:  #174 (line in Coconut source)
            if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #174 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 3):  #174 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34[0]  #174 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_match_temp_34[1]  #174 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_34[2]  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_5 = True  #174 (line in Coconut source)
            if _coconut_match_check_5:  #174 (line in Coconut source)
                x = _coconut_match_set_name_x  #174 (line in Coconut source)
                op = _coconut_match_set_name_op  #174 (line in Coconut source)
                y = _coconut_match_set_name_y  #174 (line in Coconut source)
                if _is_infix(op):  #174 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #174 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x, op, y] if _is_infix(op))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)

                    return [op, x, y]  #174 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    _coconut_match_check_5 = False  #174 (line in Coconut source)

        if not _coconut_match_check_5:  #175 (line in Coconut source)
            if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #175 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 0):  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_5 = True  #175 (line in Coconut source)
            if _coconut_match_check_5:  #175 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #175 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)

                return _DEFAULTS  #175 (line in Coconut source)

        if not _coconut_match_check_5:  #176 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("words" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("words")  #176 (line in Coconut source)
                _coconut_match_set_name_words = _coconut_match_temp_36  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_5 = True  #176 (line in Coconut source)
            if _coconut_match_check_5:  #176 (line in Coconut source)
                words = _coconut_match_set_name_words  #176 (line in Coconut source)

                return words  #176 (line in Coconut source)



        if _coconut_match_check_5 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _names_in', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




def _is_infix(name: str) -> bool:  #179 (line in Coconut source)
    return name[0] != "(" and not name[0].isalpha()  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_infix)  #179 (line in Coconut source)


def _prefix(name: str) -> str:  #182 (line in Coconut source)
    return name[1:-1] if name[0] == "`" else f"({name})"  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix)  #182 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    def _call(func: str, args: _coconut.typing.Sequence[str]) -> str:  #185 (line in Coconut source)
        """A function with arguments, as they're written."""  #185 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #188 (line in Coconut source)
        _coconut_case_item_9 = args  #188 (line in Coconut source)
        if _coconut.bool():  #188 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #188 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 2  #188 (line in Coconut source)
            x = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #188 (line in Coconut source)
            y = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #188 (line in Coconut source)
            if _is_infix(func):  #188 (line in Coconut source)
                return f"{x} {func} {y}"  #188 (line in Coconut source)
        return " ".join([_prefix(func) if _is_infix(func) else func, *args])  #189 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_match_params('0 func, args', {"func": 'str', "args": '_coconut.typing.Sequence[str]', "return": 'str'})  #185 (line in Coconut source)
    def _call(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """A function with arguments, as they're written."""  #185 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        if not _coconut_match_check_6:  #188 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #188 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #188 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #188 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 2):  #188 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37[0]  #188 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_37[1]  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_6 = True  #188 (line in Coconut source)
            if _coconut_match_check_6:  #188 (line in Coconut source)
                func = _coconut_match_set_name_func  #188 (line in Coconut source)
                x = _coconut_match_set_name_x  #188 (line in Coconut source)
                y = _coconut_match_set_name_y  #188 (line in Coconut source)
                if _is_infix(func):  #188 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #188 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [x, y] if _is_infix(func))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #188 (line in Coconut source)

                    return f"{x} {func} {y}"  #188 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_6 = False  #188 (line in Coconut source)

        if not _coconut_match_check_6:  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #189 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #189 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_38  #189 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_39  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_6 = True  #189 (line in Coconut source)
            if _coconut_match_check_6:  #189 (line in Coconut source)
                func = _coconut_match_set_name_func  #189 (line in Coconut source)
                args = _coconut_match_set_name_args  #189 (line in Coconut source)

                return " ".join([_prefix(func) if _is_infix(func) else func, *args])  #189 (line in Coconut source)



        if _coconut_match_check_6 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _call', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




if TYPE_CHECKING:  #192 (line in Coconut source)
    def _primed(name: str) -> str:  #192 (line in Coconut source)
        """The name of a mutant."""  #192 (line in Coconut source)

        _coconut_case_item_10 = name  #195 (line in Coconut source)
        if _coconut.bool():  #195 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #195 (line in Coconut source)
            return f"`{_coconut_case_name_0[:-1]}'`"  #195 (line in Coconut source)
        _coconut_case_item_11 = name  #196 (line in Coconut source)
        if _coconut.bool():  #196 (line in Coconut source)
            _coconut_case_name_1 = _coconut_sentinel  #196 (line in Coconut source)
            return f"({_coconut_case_name_1[:-1]}-)"  #196 (line in Coconut source)
        return name + ("-" if _is_infix(name) else "'")  #197 (line in Coconut source)


# Showing:


else:  #192 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'str', "return": 'str'})  #192 (line in Coconut source)
    def _primed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)
        """The name of a mutant."""  #192 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        if not _coconut_match_check_7:  #195 (line in Coconut source)
            if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("`")):  #195 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0][1:]  #195 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_40  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_7 = True  #195 (line in Coconut source)
            if _coconut_match_check_7:  #195 (line in Coconut source)
                name = _coconut_match_set_name_name  #195 (line in Coconut source)

                return f"`{name[:-1]}'`"  #195 (line in Coconut source)

        if not _coconut_match_check_7:  #196 (line in Coconut source)
            if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("(")):  #196 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0][1:]  #196 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_41  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_7 = True  #196 (line in Coconut source)
            if _coconut_match_check_7:  #196 (line in Coconut source)
                name = _coconut_match_set_name_name  #196 (line in Coconut source)

                return f"({name[:-1]}-)"  #196 (line in Coconut source)

        if not _coconut_match_check_7:  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #197 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_42  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_7 = True  #197 (line in Coconut source)
            if _coconut_match_check_7:  #197 (line in Coconut source)
                name = _coconut_match_set_name_name  #197 (line in Coconut source)

                return name + ("-" if _is_infix(name) else "'")  #197 (line in Coconut source)






        if _coconut_match_check_7 is False:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _primed', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)




@_coconut_tco  #203 (line in Coconut source)
def showMutantAsTuple(names: _coconut.typing.Sequence[str], x: T.Any, new: T.Any, tp: T.Any=None) -> str:  #203 (line in Coconut source)
    """
    showMutantAsTuple :: ShowMutable a => [String] -> a -> a -> String
    -- a mutant as functions, with these names for the original: "sort xs",
    --  or "x + y"
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_as_tuple)(names, flatten(mutantS(x, new, tp)))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showMutantAsTuple)  #203 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def showMutantNested(names: _coconut.typing.Sequence[str], x: T.Any, new: T.Any, tp: T.Any=None) -> str:  #212 (line in Coconut source)
    """
    showMutantNested :: ShowMutable a => [String] -> a -> a -> String
    -- with a case for each argument
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_as_tuple)(names, mutantS(x, new, tp))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showMutantNested)  #212 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def showMutantDefinition(names: _coconut.typing.Sequence[str], x: T.Any, new: T.Any, tp: T.Any=None) -> str:  #220 (line in Coconut source)
    """
    showMutantDefinition :: ShowMutable a => [String] -> a -> a -> String
    -- as definitions of other functions, such as sort'
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(_as_bindings)(True, names, flatten(mutantS(x, new, tp)))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showMutantDefinition)  #220 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def showMutantBindings(names: _coconut.typing.Sequence[str], x: T.Any, new: T.Any, tp: T.Any=None) -> str:  #228 (line in Coconut source)
    """
    showMutantBindings :: ShowMutable a => [String] -> a -> a -> String
    -- only what's different
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_as_bindings)(False, names, flatten(mutantS(x, new, tp)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showMutantBindings)  #228 (line in Coconut source)


if TYPE_CHECKING:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    def _shown(m: MutantS) -> str:  #236 (line in Coconut source)
        """
    showMutantS :: MutantS -> String
    """  #236 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #236 (line in Coconut source)
            if _coconut.isinstance(m, Unmutated) or _coconut.isinstance(m, Atom) or _coconut.isinstance(m, Tuple) or _coconut.isinstance(m, Function):  #236 (line in Coconut source)
                pass  #236 (line in Coconut source)
            else:  #236 (line in Coconut source)
                _coconut.match_must_be_total(m)  #236 (line in Coconut source)
        if (_coconut.isinstance(m, Unmutated) or _coconut.isinstance(m, Atom)):  #241 (line in Coconut source)
            s = _coconut_sentinel  #241 (line in Coconut source)
            return s  #241 (line in Coconut source)
        if _coconut.isinstance(m, Tuple):  #242 (line in Coconut source)
            parts = m.parts  #242 (line in Coconut source)
            return showTuple([*map(_shown, parts),])  #242 (line in Coconut source)
        if _coconut.isinstance(m, Function):  #243 (line in Coconut source)
            bindings = m.bindings  #243 (line in Coconut source)
            return _lambda(["??",], bindings)  #243 (line in Coconut source)


        raise _coconut.NotImplementedError  #236 (line in Coconut source)
else:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    @_coconut_match_params('1 m', {"m": 'MutantS', "return": 'str'})  #236 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)
        """
    showMutantS :: MutantS -> String
    """  #236 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        if not _coconut_match_check_8:  #241 (line in Coconut source)
            if _coconut_match_args_len == 1:  #241 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #241 (line in Coconut source)
                if not _coconut_match_kwargs:  #241 (line in Coconut source)
                    _coconut_match_check_8 = True  #241 (line in Coconut source)
            if _coconut_match_check_8:  #241 (line in Coconut source)
                _coconut_match_check_8 = False  #241 (line in Coconut source)
                if not _coconut_match_check_8:  #241 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Unmutated):  #241 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Unmutated and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Unmutated, 'Unmutated', 1)  #241 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #241 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_44[0]  #241 (line in Coconut source)
                            _coconut_match_check_8 = True  #241 (line in Coconut source)
                    if _coconut_match_check_8:  #241 (line in Coconut source)
                        s = _coconut_match_set_name_s  #241 (line in Coconut source)

                if not _coconut_match_check_8:  #241 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43  #241 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, Atom):  #241 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Atom and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, Atom, 'Atom', 1)  #241 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #241 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_46[0]  #241 (line in Coconut source)
                            _coconut_match_check_8 = True  #241 (line in Coconut source)
                    if _coconut_match_check_8:  #241 (line in Coconut source)
                        s = _coconut_match_set_name_s  #241 (line in Coconut source)

            if _coconut_match_check_8:  #241 (line in Coconut source)

                return s  #241 (line in Coconut source)

        if not _coconut_match_check_8:  #242 (line in Coconut source)
            if _coconut_match_args_len == 1:  #242 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #242 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Tuple):  #242 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Tuple and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, Tuple, 'Tuple', 1)  #242 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #242 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_48[0]  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_8 = True  #242 (line in Coconut source)
            if _coconut_match_check_8:  #242 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #242 (line in Coconut source)

                return _coconut_tail_call_of(showTuple)([*map(_shown, parts),])  #242 (line in Coconut source)

        if not _coconut_match_check_8:  #243 (line in Coconut source)
            if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Function):  #243 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Function and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Function, 'Function', 1)  #243 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #243 (line in Coconut source)
                        _coconut_match_set_name_bindings = _coconut_match_temp_50[0]  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_8 = True  #243 (line in Coconut source)
            if _coconut_match_check_8:  #243 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #243 (line in Coconut source)

                return _coconut_tail_call_of(_lambda)(["??",], bindings)  #243 (line in Coconut source)



        if _coconut_match_check_8 is False:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)




if TYPE_CHECKING:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def _as_tuple(names: _coconut.typing.Sequence[str], m: MutantS) -> str:  #246 (line in Coconut source)

        if _coconut.isinstance(m, Tuple):  #248 (line in Coconut source)
            parts = m.parts  #248 (line in Coconut source)
            return showTuple(  #249 (line in Coconut source)
                [_part(name, m) for name, m in zip(_or_usual(names, _FUNCTIONS), parts)])  #250 (line in Coconut source)
        return _as_tuple(names, Tuple([m,]))  #252 (line in Coconut source)


else:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    @_coconut_match_params('0 names, m', {"names": '_coconut.typing.Sequence[str]', "m": 'MutantS', "return": 'str'})  #246 (line in Coconut source)
    def _as_tuple(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)

        while True:  #246 (line in Coconut source)
            _coconut_match_check_9 = False  # type: _coconut.bool  #246 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
            if not _coconut_match_check_9:  #248 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("names" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_args[0]  #248 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1]  #248 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, Tuple):  #248 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Tuple and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, Tuple, 'Tuple', 1)  #248 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #248 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_52[0]  #248 (line in Coconut source)
                            if not _coconut_match_kwargs:  #248 (line in Coconut source)
                                _coconut_match_check_9 = True  #248 (line in Coconut source)
                if _coconut_match_check_9:  #248 (line in Coconut source)
                    names = _coconut_match_set_name_names  #248 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #248 (line in Coconut source)

                    return _coconut_tail_call_of(showTuple)(  #249 (line in Coconut source)
                        [_part(name, m) for name, m in zip(_or_usual(names, _FUNCTIONS), parts)])  #250 (line in Coconut source)

            if not _coconut_match_check_9:  #252 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("names")  #252 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #252 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_53  #252 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_54  #252 (line in Coconut source)
                    if not _coconut_match_kwargs:  #252 (line in Coconut source)
                        _coconut_match_check_9 = True  #252 (line in Coconut source)
                if _coconut_match_check_9:  #252 (line in Coconut source)
                    names = _coconut_match_set_name_names  #252 (line in Coconut source)
                    m = _coconut_match_set_name_m  #252 (line in Coconut source)

                    try:  #252 (line in Coconut source)
                        _coconut_tre_check_0 = _as_tuple is _coconut_recursive_func_1  #252 (line in Coconut source)
                    except _coconut.NameError:  #252 (line in Coconut source)
                        _coconut_tre_check_0 = False  #252 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #252 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (names, Tuple([m,]),), {}  #252 (line in Coconut source)
                        continue  #252 (line in Coconut source)
                    else:  #252 (line in Coconut source)
                        return _coconut_tail_call_of(_as_tuple)(names, Tuple([m,]))  #252 (line in Coconut source)




            if _coconut_match_check_9 is False:  #246 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _as_tuple', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)
            return None  #246 (line in Coconut source)

    _coconut_recursive_func_1 = _as_tuple  #246 (line in Coconut source)



if TYPE_CHECKING:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def _part(name: str, m: MutantS) -> str:  #255 (line in Coconut source)

        if _coconut.isinstance(m, Unmutated):  #257 (line in Coconut source)
            return name  #257 (line in Coconut source)
        if _coconut.isinstance(m, Function):  #258 (line in Coconut source)
            bindings = m.bindings  #258 (line in Coconut source)
            return _lambda(_names_in(name.split()), bindings)  #258 (line in Coconut source)
        return _shown(m)  #259 (line in Coconut source)


else:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    @_coconut_match_params('0 name, m', {"name": 'str', "m": 'MutantS', "return": 'str'})  #255 (line in Coconut source)
    def _part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        if not _coconut_match_check_10:  #257 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #257 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #257 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Unmutated):  #257 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is Unmutated and _coconut.len(_coconut_match_temp_55) == 1 else _coconut_match_data_fields(_coconut_match_temp_55, Unmutated, 'Unmutated', 1)  #257 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_10 = True  #257 (line in Coconut source)
            if _coconut_match_check_10:  #257 (line in Coconut source)
                name = _coconut_match_set_name_name  #257 (line in Coconut source)

                return name  #257 (line in Coconut source)

        if not _coconut_match_check_10:  #258 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #258 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #258 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Function):  #258 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Function and _coconut.len(_coconut_match_temp_57) == 1 else _coconut_match_data_fields(_coconut_match_temp_57, Function, 'Function', 1)  #258 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_bindings = _coconut_match_temp_58[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_10 = True  #258 (line in Coconut source)
            if _coconut_match_check_10:  #258 (line in Coconut source)
                name = _coconut_match_set_name_name  #258 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #258 (line in Coconut source)

                return _coconut_tail_call_of(_lambda)(_names_in(name.split()), bindings)  #258 (line in Coconut source)

        if not _coconut_match_check_10:  #259 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #259 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_59  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_10 = True  #259 (line in Coconut source)
            if _coconut_match_check_10:  #259 (line in Coconut source)
                m = _coconut_match_set_name_m  #259 (line in Coconut source)

                return _coconut_tail_call_of(_shown)(m)  #259 (line in Coconut source)



        if _coconut_match_check_10 is False:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _part', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)




if TYPE_CHECKING:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    def _as_bindings(new: bool, names: _coconut.typing.Sequence[str], m: MutantS) -> str:  #262 (line in Coconut source)

        if _coconut.isinstance(m, Tuple):  #264 (line in Coconut source)
            parts = m.parts  #264 (line in Coconut source)
            return "".join(  #264 (line in Coconut source)
                [_binding(new, _names_in(name.split()), m)  #265 (line in Coconut source)
                for name, m in zip([*names, *_FUNCTIONS], parts)])  #266 (line in Coconut source)
        return _as_bindings(new, names, Tuple([m,]))  #268 (line in Coconut source)


else:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    @_coconut_match_params('0 new, names, m', {"new": 'bool', "names": '_coconut.typing.Sequence[str]', "m": 'MutantS', "return": 'str'})  #262 (line in Coconut source)
    def _as_bindings(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)

        while True:  #262 (line in Coconut source)
            _coconut_match_check_11 = False  # type: _coconut.bool  #262 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
            if not _coconut_match_check_11:  #264 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("new" not in _coconut_match_kwargs) and ("names" not in _coconut_match_kwargs):  #264 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_args[0]  #264 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_args[1]  #264 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2]  #264 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, Tuple):  #264 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is Tuple and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, Tuple, 'Tuple', 1)  #264 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #264 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_61[0]  #264 (line in Coconut source)
                            if not _coconut_match_kwargs:  #264 (line in Coconut source)
                                _coconut_match_check_11 = True  #264 (line in Coconut source)
                if _coconut_match_check_11:  #264 (line in Coconut source)
                    new = _coconut_match_set_name_new  #264 (line in Coconut source)
                    names = _coconut_match_set_name_names  #264 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #264 (line in Coconut source)

                    return "".join(  #264 (line in Coconut source)
                        [_binding(new, _names_in(name.split()), m)  #265 (line in Coconut source)
                        for name, m in zip([*names, *_FUNCTIONS], parts)])  #266 (line in Coconut source)

            if not _coconut_match_check_11:  #268 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("new" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("new")  #268 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #268 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #268 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_62  #268 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_63  #268 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_64  #268 (line in Coconut source)
                    if not _coconut_match_kwargs:  #268 (line in Coconut source)
                        _coconut_match_check_11 = True  #268 (line in Coconut source)
                if _coconut_match_check_11:  #268 (line in Coconut source)
                    new = _coconut_match_set_name_new  #268 (line in Coconut source)
                    names = _coconut_match_set_name_names  #268 (line in Coconut source)
                    m = _coconut_match_set_name_m  #268 (line in Coconut source)

                    try:  #268 (line in Coconut source)
                        _coconut_tre_check_0 = _as_bindings is _coconut_recursive_func_2  #268 (line in Coconut source)
                    except _coconut.NameError:  #268 (line in Coconut source)
                        _coconut_tre_check_0 = False  #268 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #268 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (new, names, Tuple([m,]),), {}  #268 (line in Coconut source)
                        continue  #268 (line in Coconut source)
                    else:  #268 (line in Coconut source)
                        return _coconut_tail_call_of(_as_bindings)(new, names, Tuple([m,]))  #268 (line in Coconut source)




            if _coconut_match_check_11 is False:  #262 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _as_bindings', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)
            return None  #262 (line in Coconut source)

    _coconut_recursive_func_2 = _as_bindings  #262 (line in Coconut source)



if TYPE_CHECKING:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def _binding(new: bool, names: _coconut.typing.Sequence[str], m: MutantS) -> str:  #271 (line in Coconut source)

        if (_coconut.isinstance(m, Unmutated) or _coconut.isinstance(m, Function) and _coconut.isinstance(m.bindings, _coconut.abc.Sequence) and not _coconut.isinstance(m.bindings, (_coconut.str, _coconut.bytes)) and _coconut.len(m.bindings) == 0) and _coconut.bool():  #273 (line in Coconut source)
            return ""  #273 (line in Coconut source)
        if _coconut.isinstance(m, Function):  #274 (line in Coconut source)
            bindings = m.bindings  #274 (line in Coconut source)
            return _equations(new, names, bindings)  #274 (line in Coconut source)
        _coconut_case_m_0 = _coconut_sentinel  #275 (line in Coconut source)
        return (  #275 (line in Coconut source)
            (beside)(f"{_call(_primed(names[0]) if new else names[0], [])} = ", _shown(_coconut_case_m_0)))  #276 (line in Coconut source)


else:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    @_coconut_match_params('0 new, names, m', {"new": 'bool', "names": '_coconut.typing.Sequence[str]', "m": 'MutantS', "return": 'str'})  #271 (line in Coconut source)
    def _binding(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
        if not _coconut_match_check_12:  #273 (line in Coconut source)
            if _coconut_match_args_len == 3:  #273 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2]  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_12 = True  #273 (line in Coconut source)
            _coconut_match_temp_66 = False  #273 (line in Coconut source)
            if _coconut_match_check_12:  #273 (line in Coconut source)
                _coconut_match_check_12 = False  #273 (line in Coconut source)
                if not _coconut_match_check_12:  #273 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_65, Unmutated):  #273 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is Unmutated and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, Unmutated, 'Unmutated', 1)  #273 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #273 (line in Coconut source)
                            _coconut_match_check_12 = True  #273 (line in Coconut source)

                if not _coconut_match_check_12:  #273 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_65  #273 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, Function):  #273 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is Function and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, Function, 'Function', 1)  #273 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #273 (line in Coconut source)
                            _coconut_match_temp_70 = _coconut_match_temp_69[0]  #273 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_70, _coconut.list) or _coconut.isinstance(_coconut_match_temp_70, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_70, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_70) == 0):  #273 (line in Coconut source)
                                _coconut_match_check_12 = True  #273 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_70, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_70, _coconut.str_like_types)):  #273 (line in Coconut source)
                        _coconut_match_temp_66 = True  #273 (line in Coconut source)

            if _coconut_match_check_12:  #273 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (_coconut_match_temp_66):  #273 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, Unmutated(_) | Function([]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #273 (line in Coconut source)

                return ""  #273 (line in Coconut source)

        if not _coconut_match_check_12:  #274 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("new" not in _coconut_match_kwargs) and ("names" not in _coconut_match_kwargs):  #274 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_args[0]  #274 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_args[1]  #274 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[2]  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, Function):  #274 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Function and _coconut.len(_coconut_match_temp_71) == 1 else _coconut_match_data_fields(_coconut_match_temp_71, Function, 'Function', 1)  #274 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_bindings = _coconut_match_temp_72[0]  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_12 = True  #274 (line in Coconut source)
            if _coconut_match_check_12:  #274 (line in Coconut source)
                new = _coconut_match_set_name_new  #274 (line in Coconut source)
                names = _coconut_match_set_name_names  #274 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #274 (line in Coconut source)

                return _coconut_tail_call_of(_equations)(new, names, bindings)  #274 (line in Coconut source)

        if not _coconut_match_check_12:  #275 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("new" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("new")  #275 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #275 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #275 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_73  #275 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_74  #275 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_75  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_12 = True  #275 (line in Coconut source)
            if _coconut_match_check_12:  #275 (line in Coconut source)
                new = _coconut_match_set_name_new  #275 (line in Coconut source)
                names = _coconut_match_set_name_names  #275 (line in Coconut source)
                m = _coconut_match_set_name_m  #275 (line in Coconut source)

                return _coconut_tail_call_of((beside))(f"{_call(_primed(names[0]) if new else names[0], [])} = ", _shown(m))  #276 (line in Coconut source)



        if _coconut_match_check_12 is False:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _binding', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)




if TYPE_CHECKING:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    def _lambda(names: _coconut.typing.Sequence[str], bindings: _coconut.typing.Sequence[T.Any]) -> str:  #280 (line in Coconut source)
        """
    showLambda :: [String] -> [([String],MutantS)] -> String
    """  #280 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((names,)))  #285 (line in Coconut source)
        _coconut_case_item_12 = names  #285 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bindings,)))  #285 (line in Coconut source)
        _coconut_case_item_13 = bindings  #285 (line in Coconut source)
        if _coconut.bool():  #285 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #285 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 0  #285 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #285 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 0  #285 (line in Coconut source)
            return "undefined "  #285 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((names,)))  #286 (line in Coconut source)
        _coconut_case_item_14 = names  #286 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bindings,)))  #286 (line in Coconut source)
        _coconut_case_item_15 = bindings  #286 (line in Coconut source)
        if _coconut.bool():  #286 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_14, (_coconut.str, _coconut.bytes))  #286 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) >= 1  #286 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_15, (_coconut.str, _coconut.bytes))  #286 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 0  #286 (line in Coconut source)
            name = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #286 (line in Coconut source)
            return _call(name, [])  #286 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bindings,)))  #287 (line in Coconut source)
        if _coconut.isinstance(bindings, _coconut.abc.Sequence) and not _coconut.isinstance(bindings, (_coconut.str, _coconut.bytes)) and _coconut.len(bindings) == 1 and _coconut.bool():  #287 (line in Coconut source)
            _coconut_case_item_16 = bindings[0]  # pyright: ignore[reportGeneralTypeIssues]  #287 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #287 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #287 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #287 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_17, (_coconut.str, _coconut.bytes))  #287 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 0  #287 (line in Coconut source)
            _coconut_case_m_1 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #287 (line in Coconut source)
            return _shown(_coconut_case_m_1)  #287 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bindings,)))  #288 (line in Coconut source)
        _coconut_case_item_18 = bindings  #288 (line in Coconut source)
        if _coconut.bool():  #288 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_18, (_coconut.str, _coconut.bytes))  #288 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_18) >= 1  #288 (line in Coconut source)
            _coconut_case_item_19 = _coconut_case_item_18[0]  # pyright: ignore[reportGeneralTypeIssues]  #288 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_19, (_coconut.str, _coconut.bytes))  #288 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_19) == 2  #288 (line in Coconut source)
            _coconut_case_item_20 = _coconut_case_item_19[0]  # pyright: ignore[reportGeneralTypeIssues]  #288 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_20, (_coconut.str, _coconut.bytes))  #288 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_20) == 0  #288 (line in Coconut source)
            return "undefined "  #288 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bindings,)))  #289 (line in Coconut source)
        _coconut_case_item_21 = bindings  #289 (line in Coconut source)
        if _coconut.bool():  #289 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_21, (_coconut.str, _coconut.bytes))  #289 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) >= 1  #289 (line in Coconut source)
            _coconut_case_item_22 = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #289 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_22, (_coconut.str, _coconut.bytes))  #289 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_22) == 2  #289 (line in Coconut source)
            args = _coconut_case_item_22[0]  # pyright: ignore[reportGeneralTypeIssues]  #289 (line in Coconut source)
            _coconut_case_bindings_0 = _coconut_case_item_21  #289 (line in Coconut source)
            _coconut_where_func_0, *_coconut_where_variables_0 = _or_usual(names, _DEFAULTS)  #293 (line in Coconut source)
            _coconut_where_bound_0 = _coconut_where_variables_0[:len(args)]  #294 (line in Coconut source)
            _coconut_where_unbound_0 = _coconut_where_variables_0[len(args):]  #295 (line in Coconut source)
            _coconut_where_cases_0 = "".join(  #296 (line in Coconut source)
                [(beside)(f"{showTuple(xs)} -> ", _result_of(  #297 (line in Coconut source)
                    _call(_coconut_where_func_0, _coconut_where_bound_0), _coconut_where_unbound_0, m))  #298 (line in Coconut source)
                for xs, m in _coconut_case_bindings_0]  #300 (line in Coconut source)
                ) + f"_ -> {_call(_coconut_where_func_0, _coconut_where_bound_0)}"  #301 (line in Coconut source)


            return (beside)(f"\\{' '.join(_coconut_where_bound_0)} -> ", (  #290 (line in Coconut source)
                f"case {showTuple(_coconut_where_bound_0)} of\n" + ((beside)("  ", _coconut_where_cases_0))))  #291 (line in Coconut source)

        raise _coconut.NotImplementedError  #280 (line in Coconut source)
else:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    @_coconut_match_params('0 names, bindings', {"names": '_coconut.typing.Sequence[str]', "bindings": '_coconut.typing.Sequence[T.Any]', "return": 'str'})  #280 (line in Coconut source)
    def _lambda(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)
        """
    showLambda :: [String] -> [([String],MutantS)] -> String
    """  #280 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

        _coconut_match_iterators_1 = _coconut_match_iterators()  #280 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
        if not _coconut_match_check_13:  #285 (line in Coconut source)
            if _coconut_match_args_len == 2:  #285 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #285 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1]  #285 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_76, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_76, _coconut.list) or _coconut.isinstance(_coconut_match_temp_76, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_76, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_76) == 0) and ((_coconut.isinstance(_coconut_match_temp_77, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_77, _coconut.list) or _coconut.isinstance(_coconut_match_temp_77, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_77, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_77) == 0):  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_13 = True  #285 (line in Coconut source)
            if _coconut_match_check_13:  #285 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #285 (line in Coconut source)
                    _coconut_match_iterators_1.clear()  #285 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_76, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_76, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_76, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_77, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_77, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_77, _coconut.str_like_types)):  #285 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #285 (line in Coconut source)

                return "undefined "  #285 (line in Coconut source)

        if not _coconut_match_check_13:  #286 (line in Coconut source)
            if _coconut_match_args_len == 2:  #286 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #286 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #286 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[1]  #286 (line in Coconut source)
                    if (_coconut.len(_coconut_match_temp_78) >= 1) and ((_coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_79, _coconut.list) or _coconut.isinstance(_coconut_match_temp_79, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_79, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_79) == 0):  #286 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_78[0]  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_13 = True  #286 (line in Coconut source)
            if _coconut_match_check_13:  #286 (line in Coconut source)
                name = _coconut_match_set_name_name  #286 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #286 (line in Coconut source)
                    _coconut_match_iterators_1.clear()  #286 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_79, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_79, _coconut.str_like_types)):  #286 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([name, *_], [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #286 (line in Coconut source)

                return _coconut_tail_call_of(_call)(name, [])  #286 (line in Coconut source)

        if not _coconut_match_check_13:  #287 (line in Coconut source)
            if _coconut_match_args_len == 2:  #287 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1]  #287 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_80, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_80, _coconut.list) or _coconut.isinstance(_coconut_match_temp_80, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_80, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_80) == 1):  #287 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_temp_80[0]  #287 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_81, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_81, _coconut.list) or _coconut.isinstance(_coconut_match_temp_81, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_81, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_81) == 2):  #287 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_temp_81[0]  #287 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_81[1]  #287 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list) or _coconut.isinstance(_coconut_match_temp_82, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_82, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_82) == 0):  #287 (line in Coconut source)
                            if not _coconut_match_kwargs:  #287 (line in Coconut source)
                                _coconut_match_check_13 = True  #287 (line in Coconut source)
            if _coconut_match_check_13:  #287 (line in Coconut source)
                m = _coconut_match_set_name_m  #287 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #287 (line in Coconut source)
                    _coconut_match_iterators_1.clear()  #287 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_80, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_80, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_80, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_81, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_81, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_81, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_82, _coconut.str_like_types)):  #287 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [([], m)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #287 (line in Coconut source)

                return _coconut_tail_call_of(_shown)(m)  #287 (line in Coconut source)

        if not _coconut_match_check_13:  #288 (line in Coconut source)
            if _coconut_match_args_len == 2:  #288 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #288 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #288 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_83) >= 1:  #288 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_temp_83[0]  #288 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list) or _coconut.isinstance(_coconut_match_temp_84, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_84, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_84) == 2):  #288 (line in Coconut source)
                            _coconut_match_temp_85 = _coconut_match_temp_84[0]  #288 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_85, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_85, _coconut.list) or _coconut.isinstance(_coconut_match_temp_85, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_85, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_85) == 0):  #288 (line in Coconut source)
                                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                                    _coconut_match_check_13 = True  #288 (line in Coconut source)
            if _coconut_match_check_13:  #288 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #288 (line in Coconut source)
                    _coconut_match_iterators_1.clear()  #288 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_84, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_85, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_85, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_85, _coconut.str_like_types)):  #288 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [([], _), *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #288 (line in Coconut source)

                return "undefined "  #288 (line in Coconut source)

        if not _coconut_match_check_13:  #289 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bindings" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("names")  #289 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bindings")  #289 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_87) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_87, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_87, "ndim", 1) != 0)):  #289 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_86  #289 (line in Coconut source)
                    _coconut_match_set_name_bindings = _coconut_match_temp_87  #289 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_temp_87), _coconut_match_temp_87)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_87) is not _coconut.list else _coconut_match_temp_87  #289 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_88) >= 1:  #289 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut_match_temp_88[0]  #289 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_89, _coconut.list) or _coconut.isinstance(_coconut_match_temp_89, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_89, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_89) == 2):  #289 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_89[0]  #289 (line in Coconut source)
                            if not _coconut_match_kwargs:  #289 (line in Coconut source)
                                _coconut_match_check_13 = True  #289 (line in Coconut source)
            if _coconut_match_check_13:  #289 (line in Coconut source)
                names = _coconut_match_set_name_names  #289 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #289 (line in Coconut source)
                args = _coconut_match_set_name_args  #289 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #289 (line in Coconut source)
                    names, bindings, = _coconut_match_iterators_1.finish((0, 0,), names, bindings)  #289 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_87, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_87, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_87, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_87, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_89, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_89, _coconut.str_like_types)):  #289 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(names, [(args, _), *_] as bindings)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #289 (line in Coconut source)

                _coconut_where_func_0, *_coconut_where_variables_0 = _or_usual(names, _DEFAULTS)  #293 (line in Coconut source)
                _coconut_where_bound_0 = _coconut_where_variables_0[:len(args)]  #294 (line in Coconut source)
                _coconut_where_unbound_0 = _coconut_where_variables_0[len(args):]  #295 (line in Coconut source)
                _coconut_where_cases_0 = "".join(  #296 (line in Coconut source)
                    [(beside)(f"{showTuple(xs)} -> ", _result_of(  #297 (line in Coconut source)
                        _call(_coconut_where_func_0, _coconut_where_bound_0), _coconut_where_unbound_0, m))  #298 (line in Coconut source)
                    for xs, m in bindings]  #300 (line in Coconut source)
                    ) + f"_ -> {_call(_coconut_where_func_0, _coconut_where_bound_0)}"  #301 (line in Coconut source)


                return _coconut_tail_call_of((beside))(f"\\{' '.join(_coconut_where_bound_0)} -> ", (  #290 (line in Coconut source)
                    f"case {showTuple(_coconut_where_bound_0)} of\n" + ((beside)("  ", _coconut_where_cases_0))))  #291 (line in Coconut source)


        if _coconut_match_check_13 is False:  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lambda', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)




if TYPE_CHECKING:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    def _result_of(called: str, unbound: _coconut.typing.Sequence[str], m: MutantS) -> str:  #304 (line in Coconut source)

        if _coconut.isinstance(m, Function):  #306 (line in Coconut source)
            bindings = m.bindings  #306 (line in Coconut source)
            return _lambda([called, *unbound], bindings)  #306 (line in Coconut source)
        return _shown(m)  #307 (line in Coconut source)


else:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    @_coconut_match_params('0 called, unbound, m', {"called": 'str', "unbound": '_coconut.typing.Sequence[str]', "m": 'MutantS', "return": 'str'})  #304 (line in Coconut source)
    def _result_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #304 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #304 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
        if not _coconut_match_check_14:  #306 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("called" not in _coconut_match_kwargs) and ("unbound" not in _coconut_match_kwargs):  #306 (line in Coconut source)
                _coconut_match_set_name_called = _coconut_match_args[0]  #306 (line in Coconut source)
                _coconut_match_set_name_unbound = _coconut_match_args[1]  #306 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[2]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, Function):  #306 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is Function and _coconut.len(_coconut_match_temp_90) == 1 else _coconut_match_data_fields(_coconut_match_temp_90, Function, 'Function', 1)  #306 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_bindings = _coconut_match_temp_91[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_14 = True  #306 (line in Coconut source)
            if _coconut_match_check_14:  #306 (line in Coconut source)
                called = _coconut_match_set_name_called  #306 (line in Coconut source)
                unbound = _coconut_match_set_name_unbound  #306 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #306 (line in Coconut source)

                return _coconut_tail_call_of(_lambda)([called, *unbound], bindings)  #306 (line in Coconut source)

        if not _coconut_match_check_14:  #307 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #307 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_92  #307 (line in Coconut source)
                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                    _coconut_match_check_14 = True  #307 (line in Coconut source)
            if _coconut_match_check_14:  #307 (line in Coconut source)
                m = _coconut_match_set_name_m  #307 (line in Coconut source)

                return _coconut_tail_call_of(_shown)(m)  #307 (line in Coconut source)



        if _coconut_match_check_14 is False:  #304 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result_of', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)




@_coconut_tco  #310 (line in Coconut source)
def _equations(new: bool, names: _coconut.typing.Sequence[str], bindings: _coconut.typing.Sequence[T.Any]) -> str:  #310 (line in Coconut source)
    """
    showBindings :: Bool -> [String] -> [([String],MutantS)] -> String
    """  #313 (line in Coconut source)
    _coconut_where_func_1, *_coconut_where_variables_1 = _or_usual(names, _DEFAULTS)  #325 (line in Coconut source)
    _coconut_where_func__0 = _primed(_coconut_where_func_1) if new else _coconut_where_func_1  #326 (line in Coconut source)
    _coconut_where_bound_1 = _coconut_where_variables_1[:len(bindings[0][0])]  #327 (line in Coconut source)


    return _coconut_tail_call_of(table)(  #314 (line in Coconut source)
        " ", [*(  #315 (line in Coconut source)
                [xs[0], _coconut_where_func__0, xs[1], "=", _shown(m)] if len(xs) == 2 and _is_infix(_coconut_where_func__0) else  #318 (line in Coconut source)
                [_coconut_where_func__0, *xs, "=", _shown(m)]  #319 (line in Coconut source)
                for xs, m in bindings),  #320 (line in Coconut source)
            *([[*_call(_coconut_where_func__0, _coconut_where_bound_1).split(), "=", _call(_coconut_where_func_1, _coconut_where_bound_1)],] if new else [])])  #322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_equations)  #310 (line in Coconut source)


__all__ = [  #330 (line in Coconut source)
    "Atom",  #331 (line in Coconut source)
    "flatten",  #332 (line in Coconut source)
    "Function",  #333 (line in Coconut source)
    "isUnmutated",  #334 (line in Coconut source)
    "MutantS",  #335 (line in Coconut source)
    "mutantS",  #336 (line in Coconut source)
    "mutantSEq",  #337 (line in Coconut source)
    "mutantSTuple",  #338 (line in Coconut source)
    "showMutantAsTuple",  #339 (line in Coconut source)
    "showMutantBindings",  #340 (line in Coconut source)
    "showMutantDefinition",  #341 (line in Coconut source)
    "showMutantNested",  #342 (line in Coconut source)
    "Tuple",  #343 (line in Coconut source)
    "Unmutated"]  #344 (line in Coconut source)
