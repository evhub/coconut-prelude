#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe098a978

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Test/Speculate/Engine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Speculate.Engine: finds the equations, inequalities, and conditional
equations that are true of some constants.

Expressions are made smallest first, with holes for variables. One that's
equal to another in every test gives equations, and isn't used to make larger
ones, since whatever those equal is known already.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.Data.Express.Utils import boolTy  #12 (line in Coconut source)
from prelude.Data.Express.Utils import typeKey  #12 (line in Coconut source)
from prelude.Test.Speculate.CondReason import canonicalizeCEqnWith  #13 (line in Coconut source)
from prelude.Test.Speculate.CondReason import Chy  #13 (line in Coconut source)
from prelude.Test.Speculate.CondReason import cinsert  #13 (line in Coconut source)
from prelude.Test.Speculate.CondReason import Class  #13 (line in Coconut source)
from prelude.Test.Speculate.CondReason import CondEquation  #13 (line in Coconut source)
from prelude.Test.Speculate.CondReason import narrow  #13 (line in Coconut source)
import prelude.Test.Speculate.Testing as _Testing  #21 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.Speculate.Testing")  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Test.Speculate.Testing import *  # NOQA (re-exported)  #22 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Test.Speculate.Reason import append  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import complete  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import dwoBy  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import emptyThy  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import Equation  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import equivalent  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import insert  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import keepUpToLength  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import normalize  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import normalizeE  #23 (line in Coconut source)
from prelude.Test.Speculate.Reason import Thy  #23 (line in Coconut source)
from prelude.Test.Speculate.SemiReason import Shy  #36 (line in Coconut source)
from prelude.Test.Speculate.SemiReason import stheorize  #36 (line in Coconut source)


#: a theory, and the expressions of each size, up to those that are equal
if TYPE_CHECKING:  #40 (line in Coconut source)
    Found = _coconut.TypeAliasType("Found", '(_coconut.typing.Tuple[Thy, _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]])')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    Found = _coconut_type_alias('Found', '(_coconut.typing.Tuple[Thy, _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]])', _coconut.globals())  #40 (line in Coconut source)



@_coconut_tco  #43 (line in Coconut source)
def _rehole(e: Expr) -> Expr:  #43 (line in Coconut source)
    return _coconut_tail_call_of(mapVars)(holeAsTypeOf, e)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rehole)  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _expansions(tests: Testing, n: int, e: Expr) -> _coconut.typing.Sequence[Expr]:  #46 (line in Coconut source)
    """
    expansions :: Instances -> Int -> Expr -> [Expr]
    -- every way to fill an expression's holes with this many variables of
    --  each type
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(  #52 (line in Coconut source)
        lambda so_far, h: [  #53 (line in Coconut source)
            fill(partly, [(varAsTypeOf)(name, h) for name in chosen])  #54 (line in Coconut source)
            for partly in so_far  #55 (line in Coconut source)
            for chosen in cartesian_product(  #56 (line in Coconut source)
                [*_coconut_iter_getitem(tests.names(h), _coconut.slice(None, n)),], repeat=holes(e).count(h))],  #57 (line in Coconut source)
        dict.fromkeys(holes(e)),  #60 (line in Coconut source)
        [e,])  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expansions)  #46 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def theoryAndRepresentativesFromAtoms(  #65 (line in Coconut source)
    tests: Testing,  #66 (line in Coconut source)
    maxSize: int,  #67 (line in Coconut source)
    atoms: _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]],  #68 (line in Coconut source)
    keep: _coconut.typing.Callable[[Expr], bool]=const(True)  #69 (line in Coconut source)
    ) -> Found:  #70 (line in Coconut source)
    """
    theoryAndRepresentativesFromAtomsKeeping :: (Expr -> Bool) -> (Expr -> Expr -> Bool) -> Int -> [[Expr]] -> (Thy,[[Expr]])
    -- what's true of some constants, given by their sizes, and expressions
    --  of each size that aren't equal to each other
    """  #75 (line in Coconut source)
    _coconut_where_key_0 = indexKey([atom for tier in atoms for atom in tier])  #89 (line in Coconut source)


    return _coconut_tail_call_of(reduce)(  #76 (line in Coconut source)
        lambda found, n: _expand(tests, keep, atoms[n] if n < len(atoms) else [], found),  #77 (line in Coconut source)
        range(maxSize), (  #78 (line in Coconut source)
            emptyThy.updated(  #80 (line in Coconut source)
                keepE=keepUpToLength(maxSize),  #81 (line in Coconut source)
                closureLimit=2,  #82 (line in Coconut source)
                canReduceTo=dwoBy(lambda x, y: _coconut_where_key_0(x) > _coconut_where_key_0(y)),  #83 (line in Coconut source)
                sortKey=_coconut_where_key_0), []))  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(theoryAndRepresentativesFromAtoms)  #65 (line in Coconut source)


def _expand(tests: Testing, keep: _coconut.typing.Callable[[Expr], bool], atoms: _coconut.typing.Sequence[Expr], found: Found) -> Found:  #92 (line in Coconut source)
    """Goes on to expressions that are one larger."""  #93 (line in Coconut source)
    _coconut_where_known_0 = found[1]  #95 (line in Coconut source)
    _coconut_where_candidates_0 = [  #96 (line in Coconut source)
        *atoms, *(  #97 (line in Coconut source)
            e  #99 (line in Coconut source)
            for funcs, args in zip(_coconut_where_known_0, reversed(_coconut_where_known_0))  #100 (line in Coconut source)
            for e in _applications(funcs, args)  #101 (line in Coconut source)
            if keep(e))]  #102 (line in Coconut source)
    _coconut_where_thy_0, _coconut_where_es_0 = reduce(_coconut_partial(_consider, tests), _coconut_where_candidates_0, (found[0], [*_coconut_where_known_0, []]))  #105 (line in Coconut source)


    return (complete(_coconut_where_thy_0), _coconut_where_es_0)  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #92 (line in Coconut source)


def _applications(funcs: _coconut.typing.Sequence[Expr], args: _coconut.typing.Sequence[Expr]) -> _coconut.typing.Sequence[Expr]:  #108 (line in Coconut source)
    """Each function applied to each argument that it takes."""  #109 (line in Coconut source)
    return [  #110 (line in Coconut source)
        e  #111 (line in Coconut source)
        for func in funcs  #112 (line in Coconut source)
        if isFun(func)  #113 (line in Coconut source)
        for e in (func(arg) for arg in args)  #114 (line in Coconut source)
        if e.tp is not None]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applications)  #108 (line in Coconut source)


def _consider(tests: Testing, found: Found, e: Expr) -> Found:  #119 (line in Coconut source)
    """
    consider :: (Expr -> Expr -> Bool) -> Int -> Expr -> (Thy,[[Expr]]) -> (Thy,[[Expr]])
    -- adds an expression of the last size, or what it's equal to
    """  #123 (line in Coconut source)
    _coconut_where_thy_1, _coconut_where_es_1 = found  #136 (line in Coconut source)
    _coconut_where_normal_0 = _rehole(normalizeE(_coconut_where_thy_1, fastMostGeneralVariation(e)))  #137 (line in Coconut source)
    # (the normal form is only better if it has fewer variables)
    _coconut_where_schema_0 = e if len(holes(e)) <= len(holes(_coconut_where_normal_0)) else _coconut_where_normal_0  #139 (line in Coconut source)
    _coconut_where_known_1 = [other for tier in _coconut_where_es_1 for other in tier if other.tp == e.tp]  #140 (line in Coconut source)
    _coconut_where_seen_0 = _coconut_where_normal_0 in frozenset(_coconut_where_known_1)  #141 (line in Coconut source)
    _coconut_where_added_0 = [*_coconut_where_es_1[:-1], [*_coconut_where_es_1[-1], e]]  #142 (line in Coconut source)
    _coconut_where_equations_0 = [] if _coconut_where_seen_0 else [  #143 (line in Coconut source)
        equation  #144 (line in Coconut source)
        for other in _coconut_where_known_1 if tests.equal(_coconut_where_schema_0, other)  #145 (line in Coconut source)
        for equation in _equations_between(tests, _coconut_where_thy_1, _coconut_where_schema_0, other)]  #146 (line in Coconut source)


    return (  #124 (line in Coconut source)
        found if _coconut_where_seen_0 else  #125 (line in Coconut source)
        # (it's a function, or always raises an error)
        (_coconut_where_thy_1, _coconut_where_added_0) if not tests.equal(_coconut_where_normal_0, _coconut_where_normal_0)  #127 (line in Coconut source)
        else (  #128 (line in Coconut source)
            append(_coconut_where_thy_1, [*_equations_between(tests, _coconut_where_thy_1, _coconut_where_schema_0, _coconut_where_schema_0), *_coconut_where_equations_0]),  #129 (line in Coconut source)
                (_coconut_where_es_1 if any((unrepeatedVars(x) and unrepeatedVars(y) for x, y in _coconut_where_equations_0)) else _coconut_where_added_0)))  #131 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_consider)  #119 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _equations_between(tests: Testing, thy: Thy, x: Expr, y: Expr) -> _coconut.typing.Sequence[Equation]:  #150 (line in Coconut source)
    """
    equivalencesBetween :: (Expr -> Expr -> Bool) -> Expr -> Expr -> [(Expr,Expr)]
    -- the ways to fill two expressions' holes that make them equal, without
    --  those that are instances of others
    """  #155 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            kept = pair = _coconut.typing.cast(_coconut.typing.Any, None)  #156 (line in Coconut source)
        else:  #156 (line in Coconut source)
            try: kept = _coconut_lambda_locals_0['kept'] if 'kept' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #156 (line in Coconut source)
            except _coconut.NameError: pass  #156 (line in Coconut source)
            try: pair = _coconut_lambda_locals_0['pair'] if 'pair' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #156 (line in Coconut source)
            except _coconut.NameError: pass  #156 (line in Coconut source)
        @_coconut_tco  #156 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #156 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #156 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #156 (line in Coconut source)
                a = _coconut.unmatched  #156 (line in Coconut source)
                b = _coconut.unmatched  #156 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #156 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #156 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #156 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #156 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #156 (line in Coconut source)
            if _coconut_match_kwargs:  #156 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
            a = _coconut_match_set_name_a  #156 (line in Coconut source)
            b = _coconut_match_set_name_b  #156 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #156 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                return (normalize(thy, a) == normalize(thy, b) or tests.equal(a, b))  #160 (line in Coconut source)
            else:  #160 (line in Coconut source)
                _coconut_tail_operand_0 = normalize(thy, a) == normalize(thy, b)  #160 (line in Coconut source)
                if _coconut_tail_operand_0:  #160 (line in Coconut source)
                    return _coconut_tail_operand_0  #160 (line in Coconut source)
                return _coconut_tail_call_of(tests.equal)(a, b)  #160 (line in Coconut source)


        return _coconut_lambda_0  #156 (line in Coconut source)
    return _coconut_tail_call_of((list))((map)(unfoldPair, reduce(  #156 (line in Coconut source)
        lambda kept, pair: kept if any(  #157 (line in Coconut source)
            ((isInstanceOf)(pair, other) for other in kept))  #158 (line in Coconut source)
        or not (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: kept, lambda: pair, ))  #159 (line in Coconut source)
        ))(unfoldPair(pair))  #161 (line in Coconut source)
        else [*kept, pair], (  #162 (line in Coconut source)
            pair for pair in fastCanonicalVariations(foldPair((x, y)))  #164 (line in Coconut source)
            if pair.arg != pair.func.arg), [])))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_equations_between)  #150 (line in Coconut source)


def theoryFromAtoms(tests: Testing, maxSize: int, atoms: _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]) -> Thy:  #171 (line in Coconut source)
    """
    theoryFromAtoms :: (Expr -> Expr -> Bool) -> Int -> [[Expr]] -> Thy
    """  #174 (line in Coconut source)
    return theoryAndRepresentativesFromAtoms(tests, maxSize, atoms)[0]  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(theoryFromAtoms)  #171 (line in Coconut source)


def representativesFromAtoms(tests: Testing, maxSize: int, atoms: _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]:  #178 (line in Coconut source)
    """
    representativesFromAtoms :: (Expr -> Expr -> Bool) -> Int -> [[Expr]] -> [[Expr]]
    """  #181 (line in Coconut source)
    return theoryAndRepresentativesFromAtoms(tests, maxSize, atoms)[1]  #182 (line in Coconut source)


# Classes of equal expressions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(representativesFromAtoms)  #178 (line in Coconut source)


def classesFromSchemas(tests: Testing, maxVars: int, thy: Thy, es: _coconut.typing.Sequence[Expr]) -> _coconut.typing.Sequence[Class]:  #188 (line in Coconut source)
    """
    classesFromSchemas :: Instances -> Int -> Int -> Thy -> [Expr] -> [Class Expr]
    -- expressions with up to this many variables of each type, each with the
    --  others that it's equal to
    """  #193 (line in Coconut source)
    return (  #194 (line in Coconut source)
        lambda classes: [(e, others) for same in classes.values() for e, *others in same])(  #201 (line in Coconut source)
        reduce(  #194 (line in Coconut source)
        _coconut_partial(_merge_equal, tests),  #195 (line in Coconut source)
        collectby(  #196 (line in Coconut source)
            _coconut_partial(normalizeE, thy),  #197 (line in Coconut source)
            (e for schema in es for e in _expansions(tests, maxVars, schema))  #198 (line in Coconut source)
        ).values(), {}))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classesFromSchemas)  #188 (line in Coconut source)


def _merge_equal(  #204 (line in Coconut source)
    tests: Testing,  #205 (line in Coconut source)
    classes: T.Mapping[T.Any, _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]],  #206 (line in Coconut source)
    es: _coconut.typing.Sequence[Expr]  #207 (line in Coconut source)
    ) -> T.Mapping[T.Any, _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]]:  #208 (line in Coconut source)
    """Adds a class to those of its type, or to one of them that's equal to it."""  #209 (line in Coconut source)
    _coconut_where_same_0 = classes.get(es[0].tp, [])  #217 (line in Coconut source)
    _coconut_where_place_0 = next(  #218 (line in Coconut source)
        (n for n, others in enumerate(_coconut_where_same_0) if tests.equal(others[0], es[0])), None)  #219 (line in Coconut source)


    return {  #210 (line in Coconut source)
        **classes,  #211 (line in Coconut source)
        es[0].tp: (  #212 (line in Coconut source)
            [*_coconut_where_same_0, es] if _coconut_where_place_0 is None  #213 (line in Coconut source)
            else [*_coconut_where_same_0[:_coconut_where_place_0], [*_coconut_where_same_0[_coconut_where_place_0], *es], *_coconut_where_same_0[_coconut_where_place_0 + 1:]])}  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge_equal)  #204 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def classesFromSchemasAndVariables(thy: Thy, vs: _coconut.typing.Sequence[Expr], es: _coconut.typing.Sequence[Expr]) -> _coconut.typing.Sequence[Class]:  #223 (line in Coconut source)
    """
    classesFromSchemasAndVariables :: Thy -> [Expr] -> [Expr] -> [Class Expr]
    -- as classesFromSchemas, with these variables, and only going by a theory
    """  #227 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #228 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_match_set_name_e = _coconut.unmatched  #228 (line in Coconut source)
            _coconut_match_set_name_others = _coconut.unmatched  #228 (line in Coconut source)
            e = _coconut.unmatched  #231 (line in Coconut source)
            others = _coconut.unmatched  #231 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ([e, *others])', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)
        if not ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0))):  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ([e, *others])', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #228 (line in Coconut source)
        if not (_coconut.len(_coconut_match_temp_1) >= 1):  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ([e, *others])', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)
        _coconut_match_set_name_e = _coconut_match_temp_1[0]  #228 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_temp_1[1:]  #228 (line in Coconut source)
        _coconut_match_set_name_others = _coconut_match_temp_2  #228 (line in Coconut source)
        if _coconut_match_kwargs:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ([e, *others])', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)
        e = _coconut_match_set_name_e  #228 (line in Coconut source)
        others = _coconut_match_set_name_others  #228 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #228 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([e, *others])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)
        return (e, others)  #231 (line in Coconut source)

    return _coconut_tail_call_of((list))((map)((_coconut_lambda_1), collectby(  #228 (line in Coconut source)
        _coconut_partial(normalizeE, thy),  #229 (line in Coconut source)
        (e for schema in es for e in _expansions_with(vs, schema) if not hasHole(e))  #230 (line in Coconut source)
        ).values()))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classesFromSchemasAndVariables)  #223 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _expansions_with(vs: _coconut.typing.Sequence[Expr], e: Expr) -> _coconut.typing.Sequence[Expr]:  #234 (line in Coconut source)
    """
    expansionsWith :: [Expr] -> Expr -> [Expr]
    -- every way to fill an expression's holes with these variables
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(  #239 (line in Coconut source)
        lambda so_far, same: [  #240 (line in Coconut source)
            fill(partly, chosen)  #241 (line in Coconut source)
            for partly in so_far  #242 (line in Coconut source)
            for chosen in cartesian_product(  #243 (line in Coconut source)
                same, repeat=holes(e).count(holeAsTypeOf(same[0])))], [  #244 (line in Coconut source)
            [v for v in vs if v.tp == t]  #248 (line in Coconut source)
            for t in sorted(dict.fromkeys(map(typ, vs)), key=typeKey)],  #249 (line in Coconut source)
        [e,])  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expansions_with)  #234 (line in Coconut source)


def distinctFromSchemas(tests: Testing, maxVars: int, thy: Thy, es: _coconut.typing.Sequence[Expr]) -> _coconut.typing.Sequence[Expr]:  #255 (line in Coconut source)
    """
    distinctFromSchemas :: Instances -> Int -> Int -> Thy -> [Expr] -> [Expr]
    """  #258 (line in Coconut source)
    return [e for e, _ in classesFromSchemas(tests, maxVars, thy, es)]  #259 (line in Coconut source)


# Inequalities:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinctFromSchemas)  #255 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def semiTheoryFromThyAndReps(  #265 (line in Coconut source)
    tests: Testing,  #266 (line in Coconut source)
    maxVars: int,  #267 (line in Coconut source)
    thy: Thy,  #268 (line in Coconut source)
    es: _coconut.typing.Sequence[Expr]  #269 (line in Coconut source)
    ) -> Shy:  #270 (line in Coconut source)
    """
    semiTheoryFromThyAndReps :: Instances -> Int -> Int -> Thy -> [Expr] -> Shy
    """  #273 (line in Coconut source)
    _coconut_where_distinct_0 = distinctFromSchemas(  #282 (line in Coconut source)
        tests, maxVars, thy, [e for e in es if tests.isOrd(e)])  #283 (line in Coconut source)


    # Conditional equations:


    return _coconut_tail_call_of(stheorize)(  #274 (line in Coconut source)
        thy, [  #275 (line in Coconut source)
            (x, y)  #277 (line in Coconut source)
            for x in _coconut_where_distinct_0 for y in  #278 (line in Coconut source)
            _coconut_where_distinct_0 if x.tp == y.tp and x != y and tests.lessOrEqual(x, y)])  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(semiTheoryFromThyAndReps)  #265 (line in Coconut source)


def conditionalTheoryFromThyAndReps(  #290 (line in Coconut source)
    tests: Testing,  #291 (line in Coconut source)
    maxVars: int,  #292 (line in Coconut source)
    maxCondSize: int,  #293 (line in Coconut source)
    thy: Thy,  #294 (line in Coconut source)
    es: _coconut.typing.Sequence[Expr]  #295 (line in Coconut source)
    ) -> Chy:  #296 (line in Coconut source)
    """
    conditionalTheoryFromThyAndReps :: Instances -> Int -> Int -> Int -> Thy -> [Expr] -> Chy
    """  #299 (line in Coconut source)
    _coconut_where_classes_0 = classesFromSchemas(  #310 (line in Coconut source)
        tests, maxVars, thy, [e for e in es if tests.isEq(e)])  #311 (line in Coconut source)
    _coconut_where_conditions_0 = [  #313 (line in Coconut source)
        c for c in _coconut_where_classes_0 if c[0].tp == boolTy and c[0].size <= maxCondSize]  #314 (line in Coconut source)
    _coconut_where_distinct_1 = [e for e, _ in _coconut_where_classes_0 if e.tp != boolTy]  #316 (line in Coconut source)
    _coconut_where_preds_0 = [c for c, _ in _coconut_where_conditions_0 if not isAssignment(c)]  #317 (line in Coconut source)
    _coconut_where_implications_0 = dict(  #318 (line in Coconut source)
        ((p, _coconut_where_implied_0)  #319 (line in Coconut source)
        for p in _coconut_where_preds_0 if  #320 (line in Coconut source)
        (_coconut_where_implied_0 := [q for q in _coconut_where_preds_0 if tests.lessOrEqual(p, q)])))  #321 (line in Coconut source)
    _coconut_where_canonical_0 = lambda e: canonicalizeCEqnWith(thy, tests.instances, e) == e  #323 (line in Coconut source)
    _coconut_where_equations_1: _coconut.typing.Sequence[CondEquation] = [  #324 (line in Coconut source)
        (condition, x, y)  #325 (line in Coconut source)
        for x in  #326 (line in Coconut source)
        _coconut_where_distinct_1 for y in  #327 (line in Coconut source)
        _coconut_where_distinct_1 if x.tp == y.tp and x != y and _coconut_where_canonical_0((val(False), x, y))  #328 (line in Coconut source)
        for condition in narrow(lambda c: tests.condEqual(c, x, y), _coconut_where_implications_0)  #329 (line in Coconut source)
        if condition != val(False)  #330 (line in Coconut source)
        and frozenset([*x.nubVars, *y.nubVars]).issuperset(condition.nubVars)  #331 (line in Coconut source)
        and _coconut_where_canonical_0((condition, x, y))  #332 (line in Coconut source)
        and not _sub_consequence(thy, [], condition, x, y)]  #333 (line in Coconut source)


    return (  #300 (line in Coconut source)
        lambda chy: chy._replace(  #304 (line in Coconut source)
        cequations=[  #305 (line in Coconut source)
            equation for equation in chy.cequations  #306 (line in Coconut source)
            if not _sub_consequence(thy, _coconut_where_conditions_0, *equation)]))(  #307 (line in Coconut source)
        reduce(  #300 (line in Coconut source)
        lambda chy, equation: cinsert(equation, chy),  #301 (line in Coconut source)
        sorted(_coconut_where_equations_1, key=(lambda equation: thy.sortKey(foldTrio(equation)))),  #302 (line in Coconut source)
        Chy([], _coconut_where_implications_0, _coconut_where_conditions_0, thy)))  #303 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditionalTheoryFromThyAndReps)  #290 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _sub_consequence(  #337 (line in Coconut source)
    thy: Thy,  #338 (line in Coconut source)
    conditions: _coconut.typing.Sequence[Class],  #339 (line in Coconut source)
    condition: Expr,  #340 (line in Coconut source)
    x: Expr,  #341 (line in Coconut source)
    y: Expr  #342 (line in Coconut source)
    ) -> bool:  #343 (line in Coconut source)
    """
    subConsequence :: Thy -> [Class Expr] -> Expr -> Expr -> Expr -> Bool
    -- whether two expressions are equal just because a condition such as
    --  a == b is, or one that's equal to it
    """  #348 (line in Coconut source)
    _coconut_where_equation_0 = unEquation(condition)  #360 (line in Coconut source)
    _coconut_where_once_0 = thy.updated(closureLimit=1)  #361 (line in Coconut source)


    if _coconut_where_equation_0 is None:  #350 (line in Coconut source)
        return _coconut_tail_call_of(any)((_sub_consequence(thy, conditions, other, x, y)  #350 (line in Coconut source)
            for c, others in conditions if c == condition  #351 (line in Coconut source)
            for other in others))  #352 (line in Coconut source)
    if TYPE_CHECKING:  #349 (line in Coconut source)
        return any(((isSubexprOf)  #354 (line in Coconut source)
            (  #353 (line in Coconut source)
            part, e) and equivalent(  #354 (line in Coconut source)
                _coconut_where_once_0, substituteSubexprs(e, {part: whole}), other)  #355 (line in Coconut source)
            for e, other in ((x, y), (y, x))  #357 (line in Coconut source)
            for part, whole in (_coconut_where_equation_0, _coconut_where_equation_0[::-1]))  #358 (line in Coconut source)
            ) or equivalent(insert(_coconut_where_equation_0, thy).updated(closureLimit=1), x, y)  #359 (line in Coconut source)
    else:  #354 (line in Coconut source)
        _coconut_tail_operand_1 = any(((isSubexprOf)  #354 (line in Coconut source)
            (  #353 (line in Coconut source)
            part, e) and equivalent(  #354 (line in Coconut source)
                _coconut_where_once_0, substituteSubexprs(e, {part: whole}), other)  #355 (line in Coconut source)
            for e, other in ((x, y), (y, x))  #357 (line in Coconut source)
            for part, whole in (_coconut_where_equation_0, _coconut_where_equation_0[::-1])))  #358 (line in Coconut source)
        if _coconut_tail_operand_1:  #359 (line in Coconut source)
            return _coconut_tail_operand_1  #359 (line in Coconut source)
        return _coconut_tail_call_of(equivalent)(insert(_coconut_where_equation_0, thy).updated(closureLimit=1), x, y)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sub_consequence)  #337 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #364 (line in Coconut source)

def psortBy(less: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], bool], xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]:  #364 (line in Coconut source)
    """
    psortBy :: (a -> a -> Bool) -> [a] -> [(a,a)]
    -- each thing with what comes right after it in a partial order
    """  #368 (line in Coconut source)
    _coconut_where_above_0 = [  #375 (line in Coconut source)
        {m: None for m, y in enumerate(xs) if less(x, y)} for x in xs]  #376 (line in Coconut source)


    return [  #369 (line in Coconut source)
        (xs[n], xs[m])  #370 (line in Coconut source)
        for n, places in enumerate(_coconut_where_above_0)  #371 (line in Coconut source)
        for m in places  #372 (line in Coconut source)
        if not any((m in _coconut_where_above_0[k] for k in places))]  #373 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(psortBy)  #364 (line in Coconut source)


__all__ = [  #380 (line in Coconut source)
    *_Testing.__all__,  #381 (line in Coconut source)
    "classesFromSchemas",  #382 (line in Coconut source)
    "conditionalTheoryFromThyAndReps",  #383 (line in Coconut source)
    "distinctFromSchemas",  #384 (line in Coconut source)
    "Found",  #385 (line in Coconut source)
    "psortBy",  #386 (line in Coconut source)
    "representativesFromAtoms",  #387 (line in Coconut source)
    "semiTheoryFromThyAndReps",  #388 (line in Coconut source)
    "theoryAndRepresentativesFromAtoms",  #389 (line in Coconut source)
    "theoryFromAtoms"]  #390 (line in Coconut source)
