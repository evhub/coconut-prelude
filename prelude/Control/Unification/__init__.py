#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x62b32a38

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Control/Unification/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Unification: first-order unification of terms of any structure (the unification-fd
package).

    @deriving(Functor, Foldable, Traversable)
    union Type[A]:
        data Con(name: str)
        data Fun(arg: A, res: A)

    @do
    async def example() -> T.Any:
        a, b = await freeVar, await freeVar
        # a -> Int, and b -> a
        left = UTerm(Fun(UVar(a), UTerm(Con("Int"))))
        await unify(left, UTerm(Fun(UVar(b), UVar(a))))
        return applyBindings(UVar(b))

    runIdentity(evalIntBindingT(runExceptT(example()))) == Right(UTerm(Con("Int")))

A term is a UVar, or a UTerm of a structure whose elements are terms. Any Traversable type
can be the structure. Two of them are matched if they're the same except for their elements,
but a type can have its own __zipMatch__ (see zipMatch).

What variables stand for is known by a BindingMonad: IntBindingT, or STBinding (in IntVar and
STVar), whose actions can be lifted through any transformers. Those that can fail throw a
UFailure, so they need an ExceptT, say. Haskell's operators =:= and <:= are only the functions
unify and subsumes, as an operator can't have a colon.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #30 (line in Coconut source)
    import typing as T  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    try:  #30 (line in Coconut source)
        T = _coconut.typing  #30 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #30 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #30 (line in Coconut source)

from prelude.base import inttree  #32 (line in Coconut source)
from prelude.base.classes import fmap  #33 (line in Coconut source)
from prelude.base.classes import pure  #33 (line in Coconut source)
from prelude.base.do_notation import do  #34 (line in Coconut source)
from prelude.base.foldable import toList  #35 (line in Coconut source)
from prelude.base.foldable import traverse  #35 (line in Coconut source)
from prelude.base.types import Just  #36 (line in Coconut source)
from prelude.base.types import Left  #36 (line in Coconut source)
from prelude.base.types import Nothing  #36 (line in Coconut source)
from prelude.base.types import nothing  #36 (line in Coconut source)
from prelude.base.types import Right  #36 (line in Coconut source)
from prelude.Control.Monad import foldM  #37 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #38 (line in Coconut source)
from prelude.Control.Monad.Extra import allM  #39 (line in Coconut source)
from prelude.Control.Monad.Extra import anyM  #39 (line in Coconut source)
from prelude.Control.Monad.State.Class import get  #40 (line in Coconut source)
from prelude.Control.Monad.State.Class import modify  #40 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #41 (line in Coconut source)
from prelude.Control.Unification.Types import BindingMonad  #42 (line in Coconut source)
from prelude.Control.Unification.Types import bindVar  #42 (line in Coconut source)
from prelude.Control.Unification.Types import freeVar  #42 (line in Coconut source)
from prelude.Control.Unification.Types import freeze  #42 (line in Coconut source)
from prelude.Control.Unification.Types import getVarID  #42 (line in Coconut source)
from prelude.Control.Unification.Types import lookupVar  #42 (line in Coconut source)
from prelude.Control.Unification.Types import MismatchFailure  #42 (line in Coconut source)
from prelude.Control.Unification.Types import newVar  #42 (line in Coconut source)
from prelude.Control.Unification.Types import OccursFailure  #42 (line in Coconut source)
from prelude.Control.Unification.Types import Term  #42 (line in Coconut source)
from prelude.Control.Unification.Types import UFailure  #42 (line in Coconut source)
from prelude.Control.Unification.Types import unfreeze  #42 (line in Coconut source)
from prelude.Control.Unification.Types import Unifiable  #42 (line in Coconut source)
from prelude.Control.Unification.Types import UTerm  #42 (line in Coconut source)
from prelude.Control.Unification.Types import UVar  #42 (line in Coconut source)
from prelude.Control.Unification.Types import Variable  #42 (line in Coconut source)
from prelude.Control.Unification.Types import zipMatch  #42 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #46 (line in Coconut source)



# Pruning:


@do  #55 (line in Coconut source)
@_coconut_lazy_annotated  #56 (line in Coconut source)
async def fullprune(term: Term[T.Any]) -> T.Any:  #56 (line in Coconut source)
    """
    fullprune :: BindingMonad t v m => UTerm t v -> m (UTerm t v)
    -- what a variable stands for in the end: a structure, or a free variable. The variables
    -- on the way there are changed to stand for that themselves
    """  #61 (line in Coconut source)
    if (isinstance)(term, UTerm):  #62 (line in Coconut source)
        return pure(term)  #63 (line in Coconut source)
    _coconut_case_match_to_0 = (await lookupVar(term.var))  #64 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_match_set_name_next_term = _coconut.unmatched  #65 (line in Coconut source)
        next_term = _coconut.unmatched  #65 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #65 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #65 (line in Coconut source)
            _coconut_match_set_name_next_term = _coconut_match_temp_0[0]  #65 (line in Coconut source)
            _coconut_case_match_check_0 = True  #65 (line in Coconut source)
    if _coconut_case_match_check_0:  #65 (line in Coconut source)
        next_term = _coconut_match_set_name_next_term  #65 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
        final = await fullprune(next_term)  #66 (line in Coconut source)
        await bindVar(term.var, final)  #67 (line in Coconut source)
        return pure(final)  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
        return pure(term)  #70 (line in Coconut source)



@do  #73 (line in Coconut source)
@_coconut_lazy_annotated  #74 (line in Coconut source)
async def semiprune(term: Term[T.Any]) -> T.Any:  #74 (line in Coconut source)
    """
    semiprune :: BindingMonad t v m => UTerm t v -> m (UTerm t v)
    -- as fullprune, but stops at a variable that stands for a structure
    """  #78 (line in Coconut source)
    if (isinstance)(term, UTerm):  #79 (line in Coconut source)
        return pure(term)  #80 (line in Coconut source)
    _coconut_case_match_to_1 = (await lookupVar(term.var))  #81 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_match_set_name_next_term = _coconut.unmatched  #82 (line in Coconut source)
        next_term = _coconut.unmatched  #82 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #82 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #82 (line in Coconut source)
            _coconut_match_set_name_next_term = _coconut_match_temp_1[0]  #82 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #82 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_2, UVar if TYPE_CHECKING or _coconut_type(UVar) is _coconut_type else _coconut_checkable(UVar)):  #82 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, UVar, 'UVar', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #82 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #82 (line in Coconut source)
    if _coconut_case_match_check_1:  #82 (line in Coconut source)
        next_term = _coconut_match_set_name_next_term  #82 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #82 (line in Coconut source)
        if TYPE_CHECKING:  #82 (line in Coconut source)
            assert _coconut.isinstance(next_term, UVar)  #82 (line in Coconut source)
        final = await semiprune(next_term)  #83 (line in Coconut source)
        await bindVar(term.var, final)  #84 (line in Coconut source)
        return pure(final)  #85 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #86 (line in Coconut source)
        return pure(term)  #87 (line in Coconut source)



@do  #90 (line in Coconut source)
@_coconut_lazy_annotated  #91 (line in Coconut source)
async def _structure(term: Term[T.Any]) -> T.Any:  #91 (line in Coconut source)
    """The structure that a semipruned term is, or that a semipruned variable stands for."""  #92 (line in Coconut source)
    if (isinstance)(term, UTerm):  #93 (line in Coconut source)
        return pure(Just(term.term))  #94 (line in Coconut source)
    return fmap(_coconut.operator.methodcaller("__fmap__", ((lambda _coconut_obj: _coconut_obj.term) if TYPE_CHECKING else _coconut.operator.attrgetter("term"))), lookupVar(term.var))  #95 (line in Coconut source)



@do  #98 (line in Coconut source)
@_coconut_lazy_annotated  #99 (line in Coconut source)
async def occursIn(var: T.Any, term: Term[T.Any]) -> T.Any:  #99 (line in Coconut source)
    """
    occursIn :: BindingMonad t v m => v -> UTerm t v -> m Bool
    """  #102 (line in Coconut source)
    pruned = await fullprune(term)  #103 (line in Coconut source)
    if (isinstance)(pruned, UVar):  #104 (line in Coconut source)
        return pure(pruned.var == var)  #105 (line in Coconut source)
    return anyM(_coconut_partial(occursIn, var), toList(pruned.term))  #106 (line in Coconut source)


# Free variables, and terms without the bound ones:



@do  #112 (line in Coconut source)
@_coconut_lazy_annotated  #113 (line in Coconut source)
async def _free(acc: (_coconut.typing.Tuple[frozenset[int], T.Tuple[T.Any, ...]]), term: Term[T.Any]) -> T.Any:  #113 (line in Coconut source)
    """Adds to the variables that have been seen, and to those of them that are free."""  #114 (line in Coconut source)
    seen, found = acc  #115 (line in Coconut source)
    pruned = await semiprune(term)  #116 (line in Coconut source)
    if (isinstance)(pruned, UTerm):  #117 (line in Coconut source)
        return foldM(_free, acc, toList(pruned.term))  #118 (line in Coconut source)
    number = getVarID(pruned.var)  #119 (line in Coconut source)
    if number in seen:  #120 (line in Coconut source)
        return pure(acc)  #121 (line in Coconut source)
    _coconut_case_match_to_2 = (await lookupVar(pruned.var))  #122 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #123 (line in Coconut source)
    if TYPE_CHECKING:  #123 (line in Coconut source)
        _coconut_match_set_name_bound = _coconut.unmatched  #123 (line in Coconut source)
        bound = _coconut.unmatched  #123 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #123 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #123 (line in Coconut source)
            _coconut_match_set_name_bound = _coconut_match_temp_4[0]  #123 (line in Coconut source)
            _coconut_case_match_check_2 = True  #123 (line in Coconut source)
    if _coconut_case_match_check_2:  #123 (line in Coconut source)
        bound = _coconut_match_set_name_bound  #123 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #123 (line in Coconut source)
        return _free((seen | {number}, found), bound)  #124 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #125 (line in Coconut source)
        return pure((seen | {number}, (*found, pruned.var)))  #126 (line in Coconut source)



@_coconut_tco  #129 (line in Coconut source)
def getFreeVars(term: Term[T.Any]) -> T.Any:  #129 (line in Coconut source)
    """
    getFreeVars :: BindingMonad t v m => UTerm t v -> m [v]
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(getFreeVarsAll)([term,])  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFreeVars)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def getFreeVarsAll(terms: T.Any) -> T.Any:  #136 (line in Coconut source)
    """
    getFreeVarsAll :: (BindingMonad t v m, Foldable s) => s (UTerm t v) -> m [v]
    -- each of them once
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #141 (line in Coconut source)
        lambda acc: sorted(acc[1], key=getVarID),  #142 (line in Coconut source)
        foldM(_free, (frozenset(), ()), toList(terms)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFreeVarsAll)  #136 (line in Coconut source)


@do  #147 (line in Coconut source)
@_coconut_lazy_annotated  #148 (line in Coconut source)
async def _rebuilt(  #148 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #149 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any],  #150 (line in Coconut source)
    term: Term[T.Any]  #151 (line in Coconut source)
    ) -> T.Any:  #152 (line in Coconut source)
    """
    A term where a variable is what on_free gives for it, or on_bound for what it stood for
    (rebuilt). The state is a map from the variables so far to Right of those, or to Left of a
    term that isn't done, which can't have the variable inside.
    """  #157 (line in Coconut source)
    pruned = await semiprune(term)  #158 (line in Coconut source)
    again = _coconut_partial(_rebuilt, on_free, on_bound)  #159 (line in Coconut source)
    if (isinstance)(pruned, UTerm):  #160 (line in Coconut source)
        return fmap(UTerm, traverse(again, pruned.term))  #161 (line in Coconut source)
    var, number = pruned.var, getVarID(pruned.var)  #162 (line in Coconut source)
    _coconut_case_match_to_3 = inttree.lookup(number, await get)  #163 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #164 (line in Coconut source)
    if TYPE_CHECKING:  #164 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #164 (line in Coconut source)
        _coconut_match_set_name_done = _coconut.unmatched  #164 (line in Coconut source)
        done = _coconut.unmatched  #164 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #164 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #164 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_match_temp_5[0]  #164 (line in Coconut source)
            _coconut_case_match_check_3 = True  #164 (line in Coconut source)
    if _coconut_case_match_check_3:  #164 (line in Coconut source)
        done = _coconut_match_set_name_done  #164 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #164 (line in Coconut source)
        return pure(done)  #165 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #166 (line in Coconut source)
        if TYPE_CHECKING:  #166 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #166 (line in Coconut source)
            _coconut_match_set_name_doing = _coconut.unmatched  #166 (line in Coconut source)
            doing = _coconut.unmatched  #166 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #166 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #166 (line in Coconut source)
                _coconut_match_set_name_doing = _coconut_match_temp_6[0]  #166 (line in Coconut source)
                _coconut_case_match_check_3 = True  #166 (line in Coconut source)
        if _coconut_case_match_check_3:  #166 (line in Coconut source)
            doing = _coconut_match_set_name_doing  #166 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #166 (line in Coconut source)
            return throwError(OccursFailure(var, doing))  #167 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #168 (line in Coconut source)
        result = await _replacement(on_free, on_bound, again, var, number)  #169 (line in Coconut source)
        await modify(_coconut_partial(inttree.insert, number, Right(result)))  #170 (line in Coconut source)
        return pure(result)  #171 (line in Coconut source)



@do  #174 (line in Coconut source)
@_coconut_lazy_annotated  #175 (line in Coconut source)
async def _replacement(  #175 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #176 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any],  #177 (line in Coconut source)
    again: _coconut.typing.Callable[[T.Any], T.Any],  #178 (line in Coconut source)
    var: T.Any,  #179 (line in Coconut source)
    number: int  #180 (line in Coconut source)
    ) -> T.Any:  #181 (line in Coconut source)
    _coconut_case_match_to_4 = (await lookupVar(var))  #182 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_match_set_name_bound = _coconut.unmatched  #183 (line in Coconut source)
        bound = _coconut.unmatched  #183 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #183 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #183 (line in Coconut source)
            _coconut_match_set_name_bound = _coconut_match_temp_7[0]  #183 (line in Coconut source)
            _coconut_case_match_check_4 = True  #183 (line in Coconut source)
    if _coconut_case_match_check_4:  #183 (line in Coconut source)
        bound = _coconut_match_set_name_bound  #183 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #183 (line in Coconut source)
        await modify(_coconut_partial(inttree.insert, number, Left(bound)))  #184 (line in Coconut source)
        return on_bound(await again(bound))  #185 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #186 (line in Coconut source)
        return on_free(var)  #187 (line in Coconut source)



@_coconut_tco  #190 (line in Coconut source)
def applyBindings(term: Term[T.Any]) -> T.Any:  #190 (line in Coconut source)
    """
    applyBindings
      :: (BindingMonad t v m, Fallible t v e, MonadTrans em, MonadError e (em m))
      => UTerm t v -> em m (UTerm t v)
    -- a term where all variables are free ones. It's an OccursFailure if that never ends
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), applyBindingsAll([term,]))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBindings)  #190 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def applyBindingsAll(terms: T.Any) -> T.Any:  #200 (line in Coconut source)
    """
    applyBindingsAll
      :: (BindingMonad t v m, Fallible t v e, MonadTrans em, MonadError e (em m), Traversable s)
      => s (UTerm t v) -> em m (s (UTerm t v))
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(evalStateT)(traverse(_coconut_partial(_rebuilt, _coconut_base_compose(UVar, (pure, 0, False)), pure), terms), None)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBindingsAll)  #200 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def freshen(term: Term[T.Any]) -> T.Any:  #209 (line in Coconut source)
    """
    freshen
      :: (BindingMonad t v m, Fallible t v e, MonadTrans em, MonadError e (em m))
      => UTerm t v -> em m (UTerm t v)
    -- a term with new variables, so that unifying it leaves the old one as it is
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), freshenAll([term,]))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freshen)  #209 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def freshenAll(terms: T.Any) -> T.Any:  #219 (line in Coconut source)
    """
    freshenAll
      :: (BindingMonad t v m, Fallible t v e, MonadTrans em, MonadError e (em m), Traversable s)
      => s (UTerm t v) -> em m (s (UTerm t v))
    -- terms that shared variables share the new ones
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(evalStateT)(  #226 (line in Coconut source)
        traverse(  #227 (line in Coconut source)
            _coconut_lambda_partial(_rebuilt, lambda _: fmap(UVar, freeVar), lambda term: fmap(UVar, newVar(term))), terms),  #228 (line in Coconut source)
        None)  #230 (line in Coconut source)


# Comparing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freshenAll)  #219 (line in Coconut source)


@do  #237 (line in Coconut source)
@_coconut_lazy_annotated  #238 (line in Coconut source)
async def equals(left: Term[T.Any], right: Term[T.Any]) -> T.Any:  #238 (line in Coconut source)
    """
    equals :: BindingMonad t v m => UTerm t v -> UTerm t v -> m Bool
    -- whether two terms are the same, down to the names of their free variables
    """  #242 (line in Coconut source)
    x, y = await semiprune(left), await semiprune(right)  #243 (line in Coconut source)
    if (isinstance)(x, UVar) and x == y:  #244 (line in Coconut source)
        return pure(True)  #245 (line in Coconut source)
    if type(x) is not type(y):  #246 (line in Coconut source)
        return pure(False)  #247 (line in Coconut source)
    _coconut_case_match_to_5 = (await _structure(x), await _structure(y))  #248 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #249 (line in Coconut source)
    if TYPE_CHECKING:  #249 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #249 (line in Coconut source)
        _coconut_match_set_name_s = _coconut.unmatched  #249 (line in Coconut source)
        _coconut_match_set_name_t = _coconut.unmatched  #249 (line in Coconut source)
        s = _coconut.unmatched  #249 (line in Coconut source)
        t = _coconut.unmatched  #249 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #249 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_case_match_to_5[0]  #249 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_case_match_to_5[1]  #249 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #249 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
            if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #249 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_10[0]  #249 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_11[0]  #249 (line in Coconut source)
                _coconut_case_match_check_5 = True  #249 (line in Coconut source)
    if _coconut_case_match_check_5:  #249 (line in Coconut source)
        s = _coconut_match_set_name_s  #249 (line in Coconut source)
        t = _coconut_match_set_name_t  #249 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #249 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(s), Just(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #249 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #249 (line in Coconut source)
        return _all_match(equals, s, t)  #250 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #251 (line in Coconut source)
        return pure(False)  #252 (line in Coconut source)


#: -- whether two structures match, and so do each two elements

@_coconut_tco  #256 (line in Coconut source)
def _all_match(  #256 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #257 (line in Coconut source)
    x: T.Any,  #258 (line in Coconut source)
    y: T.Any  #259 (line in Coconut source)
    ) -> T.Any:  #260 (line in Coconut source)
    _coconut_case_match_to_6 = zipMatch(x, y)  #260 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #261 (line in Coconut source)
    if TYPE_CHECKING:  #261 (line in Coconut source)
        _coconut_match_set_name_both = _coconut.unmatched  #261 (line in Coconut source)
        both = _coconut.unmatched  #261 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #261 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #261 (line in Coconut source)
            _coconut_match_set_name_both = _coconut_match_temp_12[0]  #261 (line in Coconut source)
            _coconut_case_match_check_6 = True  #261 (line in Coconut source)
    if _coconut_case_match_check_6:  #261 (line in Coconut source)
        both = _coconut_match_set_name_both  #261 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #261 (line in Coconut source)
        return _coconut_tail_call_of(allM)(  #261 (line in Coconut source)
            lambda each: test(*each.x) if (isinstance)(each, Right) else pure(True), toList(both))  #262 (line in Coconut source)
    return _coconut_tail_call_of(pure)(False)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_match)  #256 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(left: Term[T.Any], right: Term[T.Any]) -> T.Any:  #267 (line in Coconut source)
    """
    (===) :: BindingMonad t v m => UTerm t v -> UTerm t v -> m Bool
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(equals)(left, right)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def equiv(left: Term[T.Any], right: Term[T.Any]) -> T.Any:  #274 (line in Coconut source)
    """
    equiv :: BindingMonad t v m => UTerm t v -> UTerm t v -> m (Maybe (IntMap Int))
    -- whether two terms are the same except for their free variables' names: a map from the
    -- first's variables to the second's (by getVarID)
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(_equiv)(Just(frozendict()), (left, right))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equiv)  #274 (line in Coconut source)


@do  #283 (line in Coconut source)
@_coconut_match_params('2 names, _coconut_match_arg_1')  #284 (line in Coconut source)
async def _equiv(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)
    if TYPE_CHECKING:  #284 (line in Coconut source)
        _coconut_match_set_name_names = _coconut.unmatched  #284 (line in Coconut source)
        _coconut_match_set_name_left = _coconut.unmatched  #284 (line in Coconut source)
        _coconut_match_set_name_right = _coconut.unmatched  #284 (line in Coconut source)
        names = _coconut.unmatched  #284 (line in Coconut source)
        left = _coconut.unmatched  #284 (line in Coconut source)
        right = _coconut.unmatched  #284 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("names" not in _coconut_match_kwargs)):  #284 (line in Coconut source)
        raise _coconut_FunctionMatchError('async def _equiv(names, (left, right))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
    _coconut_match_set_name_names = _coconut_match_args[0]  #284 (line in Coconut source)
    _coconut_match_temp_13 = _coconut_match_args[1]  #284 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #284 (line in Coconut source)
        raise _coconut_FunctionMatchError('async def _equiv(names, (left, right))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
    _coconut_match_set_name_left = _coconut_match_temp_13[0]  #284 (line in Coconut source)
    _coconut_match_set_name_right = _coconut_match_temp_13[1]  #284 (line in Coconut source)
    if _coconut_match_kwargs:  #284 (line in Coconut source)
        raise _coconut_FunctionMatchError('async def _equiv(names, (left, right))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
    names = _coconut_match_set_name_names  #284 (line in Coconut source)
    left = _coconut_match_set_name_left  #284 (line in Coconut source)
    right = _coconut_match_set_name_right  #284 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #284 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'async def _equiv(names, (left, right))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #284 (line in Coconut source)

    if names == nothing:  #285 (line in Coconut source)
        return pure(nothing)  #286 (line in Coconut source)
    _coconut_case_match_to_7 = (await fullprune(left), await fullprune(right))  #287 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_7) if (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_7, "ndim", 1) != 0)) else -1  #288 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #288 (line in Coconut source)
        if TYPE_CHECKING:  #288 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #288 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_7,)))  #288 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #288 (line in Coconut source)
            _coconut_match_set_name_w = _coconut.unmatched  #288 (line in Coconut source)
            v = _coconut.unmatched  #288 (line in Coconut source)
            w = _coconut.unmatched  #288 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_7) == 2):  #288 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_case_match_to_7[0]  #288 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_case_match_to_7[1]  #288 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_14, UVar if TYPE_CHECKING or _coconut_type(UVar) is _coconut_type else _coconut_checkable(UVar))) and (_coconut.isinstance(_coconut_match_temp_15, UVar if TYPE_CHECKING or _coconut_type(UVar) is _coconut_type else _coconut_checkable(UVar))):  #288 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, UVar, 'UVar', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, UVar, 'UVar', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #288 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_16[0]  #288 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_17[0]  #288 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #288 (line in Coconut source)
        if _coconut_case_match_check_7:  #288 (line in Coconut source)
            v = _coconut_match_set_name_v  #288 (line in Coconut source)
            w = _coconut_match_set_name_w  #288 (line in Coconut source)
        if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)):  #288 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (UVar(v), UVar(w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #288 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #288 (line in Coconut source)
        known = fromJust(names)  #289 (line in Coconut source)
        number = known.get(getVarID(v), getVarID(w))  #290 (line in Coconut source)
        return pure(  #291 (line in Coconut source)
            Just(known | _coconut_frozendict({getVarID(v): number}))  #292 (line in Coconut source)
            if number == getVarID(w)  #293 (line in Coconut source)
            else nothing)  #294 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #296 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #296 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_7,)))  #296 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #296 (line in Coconut source)
                _coconut_match_set_name_t = _coconut.unmatched  #296 (line in Coconut source)
                s = _coconut.unmatched  #296 (line in Coconut source)
                t = _coconut.unmatched  #296 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_7) == 2):  #296 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_7[0]  #296 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_7[1]  #296 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, UTerm if TYPE_CHECKING or _coconut_type(UTerm) is _coconut_type else _coconut_checkable(UTerm))) and (_coconut.isinstance(_coconut_match_temp_19, UTerm if TYPE_CHECKING or _coconut_type(UTerm) is _coconut_type else _coconut_checkable(UTerm))):  #296 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, UTerm, 'UTerm', 1)  # type: _coconut_matched_fields  #296 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, UTerm, 'UTerm', 1)  # type: _coconut_matched_fields  #296 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #296 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_20[0]  #296 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_21[0]  #296 (line in Coconut source)
                        _coconut_case_match_check_7 = True  #296 (line in Coconut source)
            if _coconut_case_match_check_7:  #296 (line in Coconut source)
                s = _coconut_match_set_name_s  #296 (line in Coconut source)
                t = _coconut_match_set_name_t  #296 (line in Coconut source)
            if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)):  #296 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (UTerm(s), UTerm(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #296 (line in Coconut source)
            both = zipMatch(s, t)  #297 (line in Coconut source)
            return pure(nothing) if both == nothing else (  #298 (line in Coconut source)
                foldM(  #299 (line in Coconut source)
                    _equiv,  #300 (line in Coconut source)
                    names,  #301 (line in Coconut source)
                    [e.x for e in toList(fromJust(both)) if (isinstance)(e, Right)]))  #302 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #305 (line in Coconut source)
        return pure(nothing)  #306 (line in Coconut source)



@_coconut_tco  #309 (line in Coconut source)
def _coconut_op_U3d_U7e_U3d(left: Term[T.Any], right: Term[T.Any]) -> T.Any:  #309 (line in Coconut source)
    """
    (=~=) :: BindingMonad t v m => UTerm t v -> UTerm t v -> m (Maybe (IntMap Int))
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(equiv)(left, right)  #313 (line in Coconut source)


# Unifying:

#: -- the variables that are being matched, with their structures, which can't have them inside
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U7e_U3d)  #309 (line in Coconut source)


if TYPE_CHECKING:  #319 (line in Coconut source)
    _Seen = _coconut.TypeAliasType("_Seen", 'T.Mapping[int, T.Any]')  # type: _coconut.typing.TypeAlias  #319 (line in Coconut source)
else:  #319 (line in Coconut source)
    _Seen = _coconut_type_alias('_Seen', 'T.Mapping[int, T.Any]', _coconut.globals())  #319 (line in Coconut source)



@_coconut_tco  #322 (line in Coconut source)
def _see(seen: _Seen, terms: T.List[(_coconut.typing.Tuple[Term[T.Any], T.Any])]) -> T.Any:  #322 (line in Coconut source)
    """What's been seen, with each of the terms that's a variable."""  #323 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(_see_one, seen, terms)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_see)  #322 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
@_coconut_match_params('2 seen, _coconut_match_arg_1')  #327 (line in Coconut source)
def _see_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #327 (line in Coconut source)
    if TYPE_CHECKING:  #327 (line in Coconut source)
        _coconut_match_set_name_seen = _coconut.unmatched  #327 (line in Coconut source)
        _coconut_match_set_name_term = _coconut.unmatched  #327 (line in Coconut source)
        _coconut_match_set_name_structure = _coconut.unmatched  #327 (line in Coconut source)
        seen = _coconut.unmatched  #327 (line in Coconut source)
        term = _coconut.unmatched  #327 (line in Coconut source)
        structure = _coconut.unmatched  #327 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("seen" not in _coconut_match_kwargs)):  #327 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _see_one(seen, (term, structure))', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)
    _coconut_match_set_name_seen = _coconut_match_args[0]  #327 (line in Coconut source)
    _coconut_match_temp_22 = _coconut_match_args[1]  #327 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2)):  #327 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _see_one(seen, (term, structure))', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)
    _coconut_match_set_name_term = _coconut_match_temp_22[0]  #327 (line in Coconut source)
    _coconut_match_set_name_structure = _coconut_match_temp_22[1]  #327 (line in Coconut source)
    if _coconut_match_kwargs:  #327 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _see_one(seen, (term, structure))', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)
    seen = _coconut_match_set_name_seen  #327 (line in Coconut source)
    term = _coconut_match_set_name_term  #327 (line in Coconut source)
    structure = _coconut_match_set_name_structure  #327 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #327 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _see_one(seen, (term, structure))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)

    if (isinstance)(term, UTerm):  #328 (line in Coconut source)
        return _coconut_tail_call_of(pure)(seen)  #329 (line in Coconut source)
    number = getVarID(term.var)  #330 (line in Coconut source)
    if number in seen:  #331 (line in Coconut source)
        return _coconut_tail_call_of(throwError)(OccursFailure(term.var, UTerm(seen[number])))  #332 (line in Coconut source)
    return _coconut_tail_call_of(pure)({**seen, number: structure})  #333 (line in Coconut source)


if TYPE_CHECKING:  #327 (line in Coconut source)
    @_coconut_match_signature(_see_one)  # type: ignore  #327 (line in Coconut source)
    def _see_one(seen: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #327 (line in Coconut source)


@do  #336 (line in Coconut source)
@_coconut_lazy_annotated  #337 (line in Coconut source)
async def _unified(  #337 (line in Coconut source)
    occurs: bool,  #338 (line in Coconut source)
    seen: _Seen,  #339 (line in Coconut source)
    left: Term[T.Any],  #340 (line in Coconut source)
    right: Term[T.Any]  #341 (line in Coconut source)
    ) -> T.Any:  #342 (line in Coconut source)
    x, y = await semiprune(left), await semiprune(right)  #343 (line in Coconut source)
    if (isinstance)(x, UVar) and x == y:  #344 (line in Coconut source)
        return pure(y)  #345 (line in Coconut source)
    _coconut_case_match_to_8 = (x, await _structure(x), y, await _structure(y))  #346 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #347 (line in Coconut source)
    if not TYPE_CHECKING:  #347 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_8) if (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0)) else -1  #347 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 4:  #347 (line in Coconut source)
        if TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #347 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #347 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #347 (line in Coconut source)
            v = _coconut.unmatched  #347 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_8) == 4):  #347 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_case_match_to_8[0]  #347 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_case_match_to_8[1]  #347 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_23, UVar if TYPE_CHECKING or _coconut_type(UVar) is _coconut_type else _coconut_checkable(UVar))) and (_coconut.isinstance(_coconut_match_temp_24, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #347 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, UVar, 'UVar', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #347 (line in Coconut source)
                if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_26 is not None):  #347 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_25[0]  #347 (line in Coconut source)
                    _coconut_case_match_check_8 = True  #347 (line in Coconut source)
        if _coconut_case_match_check_8:  #347 (line in Coconut source)
            v = _coconut_match_set_name_v  #347 (line in Coconut source)
        if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #347 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (UVar(v), Nothing(), _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #347 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #347 (line in Coconut source)
        if TYPE_CHECKING:  #347 (line in Coconut source)
            assert _coconut.isinstance(x, UVar)  #347 (line in Coconut source)
        await _solve(occurs, v, y)  #348 (line in Coconut source)
        return pure(y if (isinstance)(y, UVar) else x)  #349 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #350 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 4:  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #350 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #350 (line in Coconut source)
                _coconut_match_set_name_v = _coconut.unmatched  #350 (line in Coconut source)
                v = _coconut.unmatched  #350 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_8) == 4):  #350 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_case_match_to_8[2]  #350 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_case_match_to_8[3]  #350 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_27, UVar if TYPE_CHECKING or _coconut_type(UVar) is _coconut_type else _coconut_checkable(UVar))) and (_coconut.isinstance(_coconut_match_temp_28, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #350 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, UVar, 'UVar', 1)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #350 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_29[0]  #350 (line in Coconut source)
                        _coconut_case_match_check_8 = True  #350 (line in Coconut source)
            if _coconut_case_match_check_8:  #350 (line in Coconut source)
                v = _coconut_match_set_name_v  #350 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #350 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, _, UVar(v), Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #350 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                assert _coconut.isinstance(y, UVar)  #350 (line in Coconut source)
            await _solve(occurs, v, x)  #351 (line in Coconut source)
            return pure(x if (isinstance)(x, UVar) else y)  #352 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #353 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 4:  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #353 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #353 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #353 (line in Coconut source)
                _coconut_match_set_name_t = _coconut.unmatched  #353 (line in Coconut source)
                s = _coconut.unmatched  #353 (line in Coconut source)
                t = _coconut.unmatched  #353 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_8) == 4):  #353 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_case_match_to_8[1]  #353 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_case_match_to_8[3]  #353 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_31, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_32, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #353 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                    if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_34 is not None):  #353 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_33[0]  #353 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_34[0]  #353 (line in Coconut source)
                        _coconut_case_match_check_8 = True  #353 (line in Coconut source)
            if _coconut_case_match_check_8:  #353 (line in Coconut source)
                s = _coconut_match_set_name_s  #353 (line in Coconut source)
                t = _coconut_match_set_name_t  #353 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #353 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(s), _, Just(t))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #353 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #353 (line in Coconut source)
            now = await _see(seen, [(x, s), (y, t)])  #354 (line in Coconut source)
            matched = await _matched(occurs, now, s, t)  #355 (line in Coconut source)
            if (isinstance)(y, UVar):  #356 (line in Coconut source)
                await bindVar(y.var, matched)  #357 (line in Coconut source)
            # (so that the variables on the left lead to the one on the right)
            result = y if (isinstance)(y, UVar) else matched  #359 (line in Coconut source)
            if (isinstance)(x, UVar):  #360 (line in Coconut source)
                await bindVar(x.var, result)  #361 (line in Coconut source)
            return pure(x if (isinstance)(x, UVar) and (isinstance)(y, UTerm) else result)  #362 (line in Coconut source)


    if _coconut_case_match_check_8 is False:  #346 (line in Coconut source)
        if TYPE_CHECKING:  #346 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #346 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) and _coconut.len(_coconut_case_match_to_8) == 4:  #346 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_8[0]  #346 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut_case_match_to_8[1]  #346 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut_case_match_to_8[2]  #346 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut_case_match_to_8[3]  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(UVar, 1)[0] or UVar):  #346 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #346 (line in Coconut source)
                        _coconut.match_already_handled()  #346 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #346 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #346 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(UVar, 1)[0] or UVar):  #346 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #346 (line in Coconut source)
                                _coconut.match_already_handled()  #346 (line in Coconut source)
                            else:  #346 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                        else:  #346 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #346 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #346 (line in Coconut source)
                                _coconut.match_already_handled()  #346 (line in Coconut source)
                            else:  #346 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                    else:  #346 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #346 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(UVar, 1)[0] or UVar):  #346 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #346 (line in Coconut source)
                                _coconut.match_already_handled()  #346 (line in Coconut source)
                            else:  #346 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                        else:  #346 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #346 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #346 (line in Coconut source)
                else:  #346 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #346 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(UVar, 1)[0] or UVar):  #346 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #346 (line in Coconut source)
                            _coconut.match_already_handled()  #346 (line in Coconut source)
                        elif _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #346 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #346 (line in Coconut source)
                                _coconut.match_already_handled()  #346 (line in Coconut source)
                            else:  #346 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #346 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #346 (line in Coconut source)
                        else:  #346 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                    else:  #346 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #346 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #346 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #346 (line in Coconut source)
                                _coconut.match_already_handled()  #346 (line in Coconut source)
                            else:  #346 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_exhaustiveness_field_3)  #346 (line in Coconut source)
                        else:  #346 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #346 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #346 (line in Coconut source)
            else:  #346 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_8, _coconut_case_match_to_8 if not _coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #346 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #346 (line in Coconut source)


@do  #365 (line in Coconut source)
@_coconut_lazy_annotated  #366 (line in Coconut source)
async def _solve(occurs: bool, var: T.Any, term: Term[T.Any]) -> T.Any:  #366 (line in Coconut source)
    if occurs and await occursIn(var, term):  #367 (line in Coconut source)
        return throwError(OccursFailure(var, term))  #368 (line in Coconut source)
    return bindVar(var, term)  #369 (line in Coconut source)



@_coconut_tco  #372 (line in Coconut source)
def _matched(  #372 (line in Coconut source)
    occurs: bool,  #373 (line in Coconut source)
    seen: _Seen,  #374 (line in Coconut source)
    x: T.Any,  #375 (line in Coconut source)
    y: T.Any  #376 (line in Coconut source)
    ) -> T.Any:  #377 (line in Coconut source)
    _coconut_case_match_to_9 = zipMatch(x, y)  #377 (line in Coconut source)
    _coconut_case_match_check_9 = False  # type: _coconut.bool  #378 (line in Coconut source)
    if TYPE_CHECKING:  #378 (line in Coconut source)
        _coconut_match_set_name_both = _coconut.unmatched  #378 (line in Coconut source)
        both = _coconut.unmatched  #378 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #378 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        if _coconut_match_temp_35 is not None:  #378 (line in Coconut source)
            _coconut_match_set_name_both = _coconut_match_temp_35[0]  #378 (line in Coconut source)
            _coconut_case_match_check_9 = True  #378 (line in Coconut source)
    if _coconut_case_match_check_9:  #378 (line in Coconut source)
        both = _coconut_match_set_name_both  #378 (line in Coconut source)
    if _coconut_case_match_check_9 is True:  #378 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(UTerm, traverse(  #378 (line in Coconut source)
            lambda each: _unified(occurs, seen, *each.x) if (isinstance)(each, Right) else pure(  #379 (line in Coconut source)
                each.x),  #380 (line in Coconut source)
            both))  #382 (line in Coconut source)
    return _coconut_tail_call_of(throwError)(MismatchFailure(x, y))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matched)  #372 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def unify(left: Term[T.Any], right: Term[T.Any]) -> T.Any:  #387 (line in Coconut source)
    """
    unify
      :: (BindingMonad t v m, Fallible t v e, MonadTrans em, MonadError e (em m))
      => UTerm t v -> UTerm t v -> em m (UTerm t v)
    -- makes two terms the same, by what their variables stand for, and gives that term. A
    -- variable that has to be inside of itself is only noticed later (by applyBindings, or
    -- by another unify), which is faster
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(_unified)(False, {}, left, right)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unify)  #387 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def unifyOccurs(left: Term[T.Any], right: Term[T.Any]) -> T.Any:  #399 (line in Coconut source)
    """
    unifyOccurs
      :: (BindingMonad t v m, Fallible t v e, MonadTrans em, MonadError e (em m))
      => UTerm t v -> UTerm t v -> em m (UTerm t v)
    -- as unify, but a variable that has to be inside of itself is an OccursFailure at once
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(_unified)(True, {}, left, right)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unifyOccurs)  #399 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def subsumes(left: Term[T.Any], right: Term[T.Any]) -> T.Any:  #409 (line in Coconut source)
    """
    subsumes
      :: (BindingMonad t v m, Fallible t v e, MonadTrans em, MonadError e (em m))
      => UTerm t v -> UTerm t v -> em m Bool
    -- whether the second is a special case of the first, which its variables are made to
    -- stand for
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(_subsumed)({}, left, right)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsumes)  #409 (line in Coconut source)


@do  #420 (line in Coconut source)
@_coconut_lazy_annotated  #421 (line in Coconut source)
async def _subsumed(seen: _Seen, left: Term[T.Any], right: Term[T.Any]) -> T.Any:  #421 (line in Coconut source)
    x, y = await semiprune(left), await semiprune(right)  #422 (line in Coconut source)
    if (isinstance)(x, UVar) and x == y:  #423 (line in Coconut source)
        return pure(True)  #424 (line in Coconut source)
    _coconut_case_match_to_10 = (x, await _structure(x), y, await _structure(y))  #425 (line in Coconut source)
    if not TYPE_CHECKING:  #426 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_sentinel  #426 (line in Coconut source)
    _coconut_case_match_check_10 = False  # type: _coconut.bool  #426 (line in Coconut source)
    if TYPE_CHECKING:  #426 (line in Coconut source)
        _coconut_case_match_to_10_orig = _coconut_case_match_to_10  #426 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_10,)))  #426 (line in Coconut source)
        _coconut_match_set_name_v = _coconut.unmatched  #426 (line in Coconut source)
        v = _coconut.unmatched  #426 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_10, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_10) == 4):  #426 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_10[0]  #426 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_case_match_to_10[1]  #426 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_37, UVar if TYPE_CHECKING or _coconut_type(UVar) is _coconut_type else _coconut_checkable(UVar))) and (_coconut.isinstance(_coconut_match_temp_38, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #426 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_37, UVar, 'UVar', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #426 (line in Coconut source)
            if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_39 is not None):  #426 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_36[0]  #426 (line in Coconut source)
                _coconut_case_match_check_10 = True  #426 (line in Coconut source)
    if _coconut_case_match_check_10:  #426 (line in Coconut source)
        v = _coconut_match_set_name_v  #426 (line in Coconut source)
    if _coconut_case_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_10, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_10, _coconut.str_like_types)):  #426 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (UVar(v), Nothing(), _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #426 (line in Coconut source)
    if _coconut_case_match_check_10 is True:  #426 (line in Coconut source)
        await bindVar(v, y)  #427 (line in Coconut source)
        return pure(True)  #428 (line in Coconut source)
    if _coconut_case_match_check_10 is False:  #429 (line in Coconut source)
        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #429 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_10,)))  #429 (line in Coconut source)
            _coconut_match_set_name_s = _coconut.unmatched  #429 (line in Coconut source)
            _coconut_match_set_name_t = _coconut.unmatched  #429 (line in Coconut source)
            s = _coconut.unmatched  #429 (line in Coconut source)
            t = _coconut.unmatched  #429 (line in Coconut source)
        _coconut_case_match_check_10 = True  #429 (line in Coconut source)
        _coconut_match_temp_40 = False  #429 (line in Coconut source)
        _coconut_match_temp_41 = False  #429 (line in Coconut source)
        if _coconut_case_match_check_10:  #429 (line in Coconut source)
            _coconut_case_match_check_10 = False  #429 (line in Coconut source)
            if not _coconut_case_match_check_10:  #429 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_10, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_10) == 4):  #429 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_case_match_to_10[0]  #429 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_case_match_to_10[1]  #429 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_case_match_to_10[3]  #429 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_36 is _coconut_match_temp_42 or _coconut.isinstance(_coconut_match_temp_42, UVar if TYPE_CHECKING or _coconut_type(UVar) is _coconut_type else _coconut_checkable(UVar)))) and (_coconut.isinstance(_coconut_match_temp_43, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_44, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #429 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_42, UVar, 'UVar', 1) if TYPE_CHECKING or _coconut_match_temp_36 is not _coconut_match_temp_42 else _coconut_match_temp_42  # type: _coconut_matched_fields  #429 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_43, Just, 'Just', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_44, Just, 'Just', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
                        if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None) and (_coconut_match_temp_47 is not None):  #429 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_46[0]  #429 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_47[0]  #429 (line in Coconut source)
                            _coconut_case_match_check_10 = True  #429 (line in Coconut source)
                if _coconut_case_match_check_10:  #429 (line in Coconut source)
                    s = _coconut_match_set_name_s  #429 (line in Coconut source)
                    t = _coconut_match_set_name_t  #429 (line in Coconut source)
                if _coconut_case_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_10, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_10, _coconut.str_like_types)):  #429 (line in Coconut source)
                    _coconut_match_temp_40 = True  #429 (line in Coconut source)

            if not _coconut_case_match_check_10:  #429 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_10, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_10) == 4):  #429 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_case_match_to_10[0]  #429 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_case_match_to_10[2]  #429 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_48, UTerm if TYPE_CHECKING or _coconut_type(UTerm) is _coconut_type else _coconut_checkable(UTerm))) and (_coconut.isinstance(_coconut_match_temp_49, UTerm if TYPE_CHECKING or _coconut_type(UTerm) is _coconut_type else _coconut_checkable(UTerm))):  #429 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_48, UTerm, 'UTerm', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, UTerm, 'UTerm', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
                        if (_coconut_match_temp_50 is not None) and (_coconut_match_temp_51 is not None):  #429 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_50[0]  #429 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_51[0]  #429 (line in Coconut source)
                            _coconut_case_match_check_10 = True  #429 (line in Coconut source)
                if _coconut_case_match_check_10:  #429 (line in Coconut source)
                    s = _coconut_match_set_name_s  #429 (line in Coconut source)
                    t = _coconut_match_set_name_t  #429 (line in Coconut source)
                if _coconut_case_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_10, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_10, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_10, _coconut.str_like_types)):  #429 (line in Coconut source)
                    _coconut_match_temp_41 = True  #429 (line in Coconut source)

        if _coconut_case_match_check_10 and not TYPE_CHECKING and (_coconut_match_temp_40 or _coconut_match_temp_41):  #429 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (UVar(_), Just(s), _, Just(t)) or (UTerm(s), _, UTerm(t), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #429 (line in Coconut source)
        if _coconut_case_match_check_10 is True:  #429 (line in Coconut source)
            if TYPE_CHECKING:  #429 (line in Coconut source)
                assert _coconut.isinstance(x, (UVar, UTerm))  #429 (line in Coconut source)
            now = await _see(seen, [(x, s), (y, t)])  #430 (line in Coconut source)
            return _all_match(_coconut_partial(_subsumed, now), s, t)  #431 (line in Coconut source)
    if _coconut_case_match_check_10 is False:  #432 (line in Coconut source)
        return pure(False)  #433 (line in Coconut source)



__all__ = [  #436 (line in Coconut source)
    "Term", "UTerm", "UVar", "freeze", "unfreeze", "UFailure", "OccursFailure",  #437 (line in Coconut source)
    "MismatchFailure", "Unifiable", "zipMatch", "Variable", "getVarID", "BindingMonad",  #438 (line in Coconut source)
    "lookupVar",  #439 (line in Coconut source)
    "freeVar",  #440 (line in Coconut source)
    "newVar",  #441 (line in Coconut source)
    "bindVar",  #442 (line in Coconut source)
    "getFreeVars",  #443 (line in Coconut source)
    "applyBindings",  #444 (line in Coconut source)
    "freshen", "_coconut_op_U3d_U3d_U3d", "_coconut_op_U3d_U7e_U3d",  #445 (line in Coconut source)
    "equals",  #448 (line in Coconut source)
    "equiv",  #449 (line in Coconut source)
    "unify",  #450 (line in Coconut source)
    "unifyOccurs",  #451 (line in Coconut source)
    "subsumes",  #452 (line in Coconut source)
    "getFreeVarsAll",  #453 (line in Coconut source)
    "applyBindingsAll",  #454 (line in Coconut source)
    "freshenAll",  #455 (line in Coconut source)
    "fullprune",  #456 (line in Coconut source)
    "semiprune",  #457 (line in Coconut source)
    "occursIn"]  #458 (line in Coconut source)
