#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1ba41824

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/Extrapolate/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Extrapolate: finds counterexamples to properties, and what they have in
common (the extrapolate package).

    check(def (xs: T.List[int]) => nub(xs) == xs)

prints

    *** Failed! Falsifiable (after 3 tests):
    [0,0]

    Generalization:
    x:x:_

    Conditional Generalization:
    x:xs  when  elem x xs

which says that the property is False for every list that begins with two
equal elements, and for every one whose first is in the rest (or rather, for
every one of them among 500 tests).

A property is a function whose parameters have types, as in Test.LeanCheck,
which also gives the values. A type's conditions are made of ==, <=, and
functions that it says itself, in a static method:

    data Exp:
        ...
        @staticmethod
        def __background__() -> Expr[] = [constant("size", size, type Exp -> int)]

or those that check gets for one property, as in
check(prop, background=[constant("count", count, type (int, int[]) -> int)]).
Where Haskell writes check `for` 1000 `withConditionSize` 6, check takes the
arguments maxTests=1000 and maxConditionSize=6.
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



if TYPE_CHECKING:  #37 (line in Coconut source)
    import typing as T  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    try:  #37 (line in Coconut source)
        T = _coconut.typing  #37 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #37 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #37 (line in Coconut source)

import prelude.Test.LeanCheck as _LeanCheck  #39 (line in Coconut source)
from prelude.base.do_notation import do  #40 (line in Coconut source)
from prelude.base.classes import pure  #41 (line in Coconut source)
from prelude.base.types import Just  #42 (line in Coconut source)
from prelude.base.types import Maybe  #42 (line in Coconut source)
from prelude.base.types import nothing  #42 (line in Coconut source)
from prelude.base.types import Unit  #42 (line in Coconut source)
from prelude.Control.Monad import void  #43 (line in Coconut source)
from prelude.Data.Express import App  #44 (line in Coconut source)
from prelude.Data.Express import Expr  #44 (line in Coconut source)
from prelude.Data.Express import showPrecExpr  #44 (line in Coconut source)
from prelude.Data.Express import size  #44 (line in Coconut source)
from prelude.Data.Express import unfoldApp  #44 (line in Coconut source)
from prelude.Data.Express import Value  #44 (line in Coconut source)
from prelude.Data.Express import value  #44 (line in Coconut source)
from prelude.Test.Extrapolate.Core import background  #45 (line in Coconut source)
from prelude.Test.Extrapolate.Core import candidateGeneralizations  #45 (line in Coconut source)
from prelude.Test.Extrapolate.Core import canonicalizeUsingHolesWith  #45 (line in Coconut source)
from prelude.Test.Extrapolate.Core import conditionalCounterExampleGeneralizations  #45 (line in Coconut source)
from prelude.Test.Extrapolate.Core import counterExampleGeneralizations  #45 (line in Coconut source)
from prelude.Test.Extrapolate.Core import instancesOf  #45 (line in Coconut source)
from prelude.Test.Extrapolate.Core import Option  #45 (line in Coconut source)
from prelude.Test.Extrapolate.Core import Tested  #45 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.LeanCheck")  # type: ignore  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Test.LeanCheck import *  # type: ignore  # NOQA (re-exported)  #55 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Test.Speculate import constant  #56 (line in Coconut source)
from prelude.Test.Speculate import mkEq  #56 (line in Coconut source)
from prelude.Test.Speculate import mkListable  #56 (line in Coconut source)
from prelude.Test.Speculate import mkNameWith  #56 (line in Coconut source)
from prelude.Test.Speculate import mkOrd  #56 (line in Coconut source)
from prelude.Test.Speculate import mkOrdLessEqual  #56 (line in Coconut source)
from prelude.Test.Speculate import reifyInstances  #56 (line in Coconut source)
from prelude.System.IO import IO  #65 (line in Coconut source)
from prelude.System.IO import putStr  #65 (line in Coconut source)


__all__ = [  #68 (line in Coconut source)
    "check",  #69 (line in Coconut source)
    "checkFor",  #70 (line in Coconut source)
    "checkResult",  #71 (line in Coconut source)
    "checkResultFor",  #72 (line in Coconut source)
    "counterExampleWithGeneralizations",  #73 (line in Coconut source)
    "background",  #74 (line in Coconut source)
    "candidateGeneralizations",  #75 (line in Coconut source)
    "instancesOf",  #76 (line in Coconut source)
    "counterExampleGeneralizations",  #77 (line in Coconut source)
    "conditionalCounterExampleGeneralizations",  #78 (line in Coconut source)
    "Option",  #79 (line in Coconut source)
    "constant",  #80 (line in Coconut source)
    "mkEq",  #81 (line in Coconut source)
    "mkListable",  #82 (line in Coconut source)
    "mkNameWith",  #83 (line in Coconut source)
    "mkOrd",  #84 (line in Coconut source)
    "mkOrdLessEqual",  #85 (line in Coconut source)
    "reifyInstances",  #86 (line in Coconut source)
    "Expr",  #87 (line in Coconut source)
    "value"]  #88 (line in Coconut source)
__all__.extend(_LeanCheck.__all__)  # NOQA (re-exported; pyright reads this form)  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def check(prop: T.Any, **options: T.Any) -> IO[Unit]:  #93 (line in Coconut source)
    """
    check :: Testable a => a -> IO ()
    -- prints a counterexample, if there is one, and its generalizations
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(void)(checkResult(prop, **options))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def checkFor(n: int, prop: T.Any, **options: T.Any) -> IO[Unit]:  #101 (line in Coconut source)
    """
    for :: Testable a => (WithOption a -> b) -> Int -> a -> b
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(check)(prop, maxTests=n, **options)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkFor)  #101 (line in Coconut source)


@do  #108 (line in Coconut source)
@_coconut_lazy_annotated  #109 (line in Coconut source)
async def checkResult(prop: T.Any, **options: T.Any) -> IO[bool]:  #109 (line in Coconut source)
    """
    checkResult :: Testable a => a -> IO Bool
    -- as check, and gives whether all tests passed
    """  #113 (line in Coconut source)
    tested = Tested(prop, Option(**options))  #114 (line in Coconut source)
    failed = _first_failure(tested)  #115 (line in Coconut source)
    await putStr(_shown(tested, failed))  #116 (line in Coconut source)
    return pure(failed is None)  #117 (line in Coconut source)



@_coconut_tco  #120 (line in Coconut source)
def checkResultFor(n: int, prop: T.Any, **options: T.Any) -> IO[bool]:  #120 (line in Coconut source)
    """
    checkResultFor :: Testable a => Int -> a -> IO Bool
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(checkResult)(prop, maxTests=n, **options)  #124 (line in Coconut source)


#: the number of a failed test, its arguments, and its error
if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkResultFor)  #120 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    _Failure = _coconut.TypeAliasType("_Failure", '(_coconut.typing.Tuple[int, Expr, _coconut.typing.Optional[BaseException]])')  # type: _coconut.typing.TypeAlias  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    _Failure = _coconut_type_alias('_Failure', '(_coconut.typing.Tuple[int, Expr, _coconut.typing.Optional[BaseException]])', _coconut.globals())  #128 (line in Coconut source)



@_coconut_tco  #131 (line in Coconut source)
def _first_failure(tested: Tested) -> _coconut.typing.Optional[_Failure]:  #131 (line in Coconut source)
    return _coconut_tail_call_of(next)((  #131 (line in Coconut source)
            (n, tested.expression(args), ran.error)  #133 (line in Coconut source)
            for n, (args, run) in enumerate(tested.results, 1)  #134 (line in Coconut source)
            for ran in [safe_call(run),]  #135 (line in Coconut source)
            if ran.error is not None or ran.result is not True),  #136 (line in Coconut source)
        None)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failure)  #131 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def counterExampleWithGeneralizations(  #142 (line in Coconut source)
    prop: T.Any,  #143 (line in Coconut source)
    **options: T.Any  #144 (line in Coconut source)
    ) -> Maybe[(_coconut.typing.Tuple[Expr, _coconut.typing.Sequence[Expr]])]:  #145 (line in Coconut source)
    """
    counterExampleWithGeneralizations :: Testable a => a -> Maybe (Expr,[Expr])
    """  #148 (line in Coconut source)
    _coconut_where_tested_0 = Tested(prop, Option(**options))  #155 (line in Coconut source)
    _coconut_where_failed_0 = _first_failure(_coconut_where_tested_0)  #156 (line in Coconut source)


    if _coconut_where_failed_0 is None:  #149 (line in Coconut source)
        return nothing  #149 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #149 (line in Coconut source)
            (_coconut_where_failed_0[1],  #151 (line in Coconut source)
            [*_generalized(_coconut_where_tested_0, _coconut_where_failed_0[1]), *_with_condition(_coconut_where_tested_0, _coconut_where_failed_0[1])]))  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterExampleWithGeneralizations)  #142 (line in Coconut source)


def _generalized(tested: Tested, e: Expr) -> _coconut.typing.Sequence[Expr]:  #159 (line in Coconut source)
    """What a counterexample can be made to without any condition."""  #160 (line in Coconut source)
    return [  #161 (line in Coconut source)
        canonicalizeUsingHolesWith(tested.names, new)  #162 (line in Coconut source)
        for new in counterExampleGeneralizations(tested.tests, e)]  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generalized)  #159 (line in Coconut source)


def _with_condition(tested: Tested, e: Expr) -> _coconut.typing.Sequence[Expr]:  #167 (line in Coconut source)
    """The first generalization that needs a condition, if there is one."""  #168 (line in Coconut source)
    return [  #169 (line in Coconut source)
        canonicalizeUsingHolesWith(tested.names, new)  #170 (line in Coconut source)
        for new in _coconut_iter_getitem(conditionalCounterExampleGeneralizations(  #171 (line in Coconut source)
            tested.tests, tested.options.maxConditionSize, tested.atoms, e), _coconut.slice(None, 1))]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_condition)  #167 (line in Coconut source)


if TYPE_CHECKING:  #177 (line in Coconut source)
    def _shown(tested: Tested, failed: _coconut.typing.Optional[_Failure]) -> str:  #177 (line in Coconut source)
        """
    showResult :: Testable a => a -> [Expr] -> Result -> String
    """  #177 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #177 (line in Coconut source)
            if failed is None or _coconut.isinstance(failed, _coconut.tuple) and _coconut.len(failed) == 3:  #177 (line in Coconut source)
                pass  #177 (line in Coconut source)
            else:  #177 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(failed, failed if not _coconut.isinstance(failed, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #177 (line in Coconut source)
        if failed is None:  #183 (line in Coconut source)
            _coconut_where_n_0 = len(tested.results)  #185 (line in Coconut source)
            return (f"+++ OK, passed {_coconut_where_n_0} tests{('' if _coconut_where_n_0 == tested.options.maxTests else ' (exhausted)')}.\n\n")  #183 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((failed,)))  #186 (line in Coconut source)
        if _coconut.isinstance(failed, _coconut.abc.Sequence) and not _coconut.isinstance(failed, (_coconut.str, _coconut.bytes)) and _coconut.len(failed) == 3:  #186 (line in Coconut source)
            n = failed[0]  # pyright: ignore[reportGeneralTypeIssues]  #186 (line in Coconut source)
            e = failed[1]  # pyright: ignore[reportGeneralTypeIssues]  #186 (line in Coconut source)
            err = failed[2]  # pyright: ignore[reportGeneralTypeIssues]  #186 (line in Coconut source)
            return "".join([(  #186 (line in Coconut source)
                        "*** Failed! Falsifiable" if err is None  #189 (line in Coconut source)
                        else f"*** Failed! Exception '{type(err).__name__}: {err}'"  #190 (line in Coconut source)
                    ) + f" (after {n} tests):\n{_arguments(e)}\n\n", *(  #191 (line in Coconut source)
                        f"Generalization:\n{_arguments(new)}\n\n"  #193 (line in Coconut source)
                        for new in _generalized(tested, e)), *(  #194 (line in Coconut source)
                        f"Conditional Generalization:\n{_arguments(new)}  when  "  #197 (line in Coconut source)
                        + f"{showPrecExpr(0, _turned(condition))}\n\n"  #198 (line in Coconut source)
                        for _, new, condition in map(unfoldApp, _with_condition(tested, e)))])  #199 (line in Coconut source)


        raise _coconut.NotImplementedError  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    @_coconut_match_params('2 tested, failed', {"tested": 'Tested', "failed": '_coconut.typing.Optional[_Failure]', "return": 'str'})  #177 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
        """
    showResult :: Testable a => a -> [Expr] -> Result -> String
    """  #177 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        if not _coconut_match_check_0:  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tested" not in _coconut_match_kwargs):  #182 (line in Coconut source)
                if _coconut_match_args[1] is None:  #182 (line in Coconut source)
                    _coconut_match_set_name_tested = _coconut_match_args[0]  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                tested = _coconut_match_set_name_tested  #182 (line in Coconut source)

                _coconut_where_n_0 = len(tested.results)  #185 (line in Coconut source)
                return (f"+++ OK, passed {_coconut_where_n_0} tests{('' if _coconut_where_n_0 == tested.options.maxTests else ' (exhausted)')}.\n\n")  #183 (line in Coconut source)


        if not _coconut_match_check_0:  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tested" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_tested = _coconut_match_args[0]  #186 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #186 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3):  #186 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0[0]  #186 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_0[1]  #186 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_0[2]  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_0 = True  #186 (line in Coconut source)
            if _coconut_match_check_0:  #186 (line in Coconut source)
                tested = _coconut_match_set_name_tested  #186 (line in Coconut source)
                n = _coconut_match_set_name_n  #186 (line in Coconut source)
                e = _coconut_match_set_name_e  #186 (line in Coconut source)
                err = _coconut_match_set_name_err  #186 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #186 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tested, (n, e, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #186 (line in Coconut source)

                return "".join([(  #186 (line in Coconut source)
                            "*** Failed! Falsifiable" if err is None  #189 (line in Coconut source)
                            else f"*** Failed! Exception '{type(err).__name__}: {err}'"  #190 (line in Coconut source)
                        ) + f" (after {n} tests):\n{_arguments(e)}\n\n", *(  #191 (line in Coconut source)
                            f"Generalization:\n{_arguments(new)}\n\n"  #193 (line in Coconut source)
                            for new in _generalized(tested, e)), *(  #194 (line in Coconut source)
                            f"Conditional Generalization:\n{_arguments(new)}  when  "  #197 (line in Coconut source)
                            + f"{showPrecExpr(0, _turned(condition))}\n\n"  #198 (line in Coconut source)
                            for _, new, condition in map(unfoldApp, _with_condition(tested, e)))])  #199 (line in Coconut source)



        if _coconut_match_check_0 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)




@_coconut_tco  #205 (line in Coconut source)
def _arguments(e: Expr) -> str:  #205 (line in Coconut source)
    """A property's arguments."""  #206 (line in Coconut source)
    _coconut_where_args_0 = unfoldApp(e)[1:]  #211 (line in Coconut source)


    if len(_coconut_where_args_0) == 1:  #208 (line in Coconut source)
        return _coconut_tail_call_of(showPrecExpr)(0, _coconut_where_args_0[0])  #208 (line in Coconut source)
    return " ".join([showPrecExpr(11, arg) for arg in _coconut_where_args_0])  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments)  #205 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _turned(e: Expr) -> Expr:  #214 (line in Coconut source)
        """
    prettify :: Expr -> Expr
    -- with the larger side of an inequality first
    """  #214 (line in Coconut source)

        if _coconut.isinstance(e, App) and _coconut.bool():  #221 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #221 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, App)  #221 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_0))[0]  #221 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Value)  #221 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Value)(_coconut_case_item_1))[0]  #221 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_0))[1]  #221 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #221 (line in Coconut source)
            if name in _OPPOSITES and size(x) < size(y):  #222 (line in Coconut source)
                return Value(_OPPOSITES[name], y.tp, None)(y, x)  #223 (line in Coconut source)
        if _coconut.isinstance(e, App):  #224 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #224 (line in Coconut source)
            arg = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #224 (line in Coconut source)
            return App(_turned(func), _turned(arg))  #224 (line in Coconut source)
        return e  #225 (line in Coconut source)


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Expr'})  #214 (line in Coconut source)
    def _turned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """
    prettify :: Expr -> Expr
    -- with the larger side of an inequality first
    """  #214 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        if not _coconut_match_check_1:  #220 (line in Coconut source)
            if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #220 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, App, 'App', 2, data=False)  #220 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #220 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #220 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_2[1]  #220 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #220 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, App, 'App', 2, data=False)  #220 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #220 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_temp_4[0]  #220 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_4[1]  #220 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_5, Value if TYPE_CHECKING or _coconut_type(Value) is _coconut_type else _coconut_checkable(Value)):  #220 (line in Coconut source)
                                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Value, 'Value', 1, data=False)  #220 (line in Coconut source)
                                    if _coconut_match_temp_6 is not None:  #220 (line in Coconut source)
                                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #220 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                                            _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                name = _coconut_match_set_name_name  #220 (line in Coconut source)
                x = _coconut_match_set_name_x  #220 (line in Coconut source)
                y = _coconut_match_set_name_y  #220 (line in Coconut source)
                if name in _OPPOSITES and size(x) < size(y):  #222 (line in Coconut source)

                    return _coconut_tail_call_of(Value(_OPPOSITES[name], y.tp, None))(y, x)  #223 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut_match_check_1 = False  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #224 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, App, 'App', 2, data=False)  #224 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8[0]  #224 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_8[1]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)
                func = _coconut_match_set_name_func  #224 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #224 (line in Coconut source)

                return _coconut_tail_call_of(App)(_turned(func), _turned(arg))  #224 (line in Coconut source)

        if not _coconut_match_check_1:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #225 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_9  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_1 = True  #225 (line in Coconut source)
            if _coconut_match_check_1:  #225 (line in Coconut source)
                e = _coconut_match_set_name_e  #225 (line in Coconut source)

                return e  #225 (line in Coconut source)



        if _coconut_match_check_1 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _turned', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




_OPPOSITES: T.Mapping[str, str] = {"<=": ">=", "<": ">"}  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)
