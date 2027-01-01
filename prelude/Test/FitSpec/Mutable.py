#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f2ff8c6

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Test/FitSpec/Mutable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.FitSpec.Mutable: values near another one, and functions that differ
from another one for a few arguments.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
from prelude.Data.Express.Utils import argumentTy  #9 (line in Coconut source)
from prelude.Data.Express.Utils import asTypeRep  #9 (line in Coconut source)
from prelude.Data.Express.Utils import isFunTy  #9 (line in Coconut source)
from prelude.Data.Express.Utils import resultTy  #9 (line in Coconut source)
from prelude.Data.Express.Utils import typeFromRep  #9 (line in Coconut source)
from prelude.Data.Typeable import typeOf  #16 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #16 (line in Coconut source)
from prelude.Test.LeanCheck.Core import concatMapT  #17 (line in Coconut source)
from prelude.Test.LeanCheck.Core import flattenT  #17 (line in Coconut source)
from prelude.Test.LeanCheck.Core import mapT  #17 (line in Coconut source)
from prelude.Test.LeanCheck.Core import products  #17 (line in Coconut source)
from prelude.Test.LeanCheck.Core import setsOf  #17 (line in Coconut source)
from prelude.Test.LeanCheck.Core import Tiered  #17 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiers  #17 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiersFrom  #17 (line in Coconut source)
from prelude.Test.LeanCheck.Tiers import deleteT  #27 (line in Coconut source)
from prelude.util import of  #28 (line in Coconut source)


#: what a mutant gives for the arguments that it's different for
if TYPE_CHECKING:  #32 (line in Coconut source)
    Changes = _coconut.TypeAliasType("Changes", '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], T.Any])]')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    Changes = _coconut_type_alias('Changes', '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], T.Any])]', _coconut.globals())  #32 (line in Coconut source)



class Mutant():  #35 (line in Coconut source)
    """
    A function that gives something else than another one for a few arguments.
    """  #38 (line in Coconut source)

    __match_args__ = ("original", "arity", "changes")  #40 (line in Coconut source)

    def __init__(self, original: T.Any, arity: int, changes: Changes) -> None:  #42 (line in Coconut source)
        self.original = original  #43 (line in Coconut source)
        self.arity = arity  #44 (line in Coconut source)
        self.changes = changes  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __call__(self, *args: T.Any) -> T.Any:  #47 (line in Coconut source)
        if len(args) < self.arity:  #48 (line in Coconut source)
            return _coconut_partial(self, *args)  #48 (line in Coconut source)
        if len(  #49 (line in Coconut source)
                args  #50 (line in Coconut source)
            ) > self.arity:  #51 (line in Coconut source)
            return _coconut_tail_call_of(of)(self(*args[:self.arity]), *args[self.arity:])  #49 (line in Coconut source)
        return (lambda y: applied(self.original, args) if y is self else y)(  #55 (line in Coconut source)
            next(  #52 (line in Coconut source)
                (y for xs, y in self.changes if xs == args),  #53 (line in Coconut source)
                self))  #54 (line in Coconut source)


    def __repr__(self) -> str:  #58 (line in Coconut source)
        return f"<Mutant of {self.original} with {[*self.changes,]}>"  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #58 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def applied(func: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #61 (line in Coconut source)
    """A function's result for all of its arguments, if it takes them at once or not."""  #62 (line in Coconut source)
    if len(args) > 1:  #63 (line in Coconut source)
        return _coconut_tail_call_of(of)(func, *args)  #63 (line in Coconut source)
    return _coconut_tail_call_of(func)(*args)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applied)  #61 (line in Coconut source)


def argumentTypes(t: TypeRep) -> _coconut.typing.Sequence[TypeRep]:  #66 (line in Coconut source)
    """The types of all of a function's arguments."""  #67 (line in Coconut source)
    return [argumentTy(t), *argumentTypes(resultTy(t))] if isFunTy(t) else []  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argumentTypes)  #66 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def finalType(t: TypeRep) -> TypeRep:  #71 (line in Coconut source)
    while True:  #71 (line in Coconut source)
        if isFunTy(t):  #71 (line in Coconut source)
            try:  #71 (line in Coconut source)
                _coconut_tre_check_0 = finalType is _coconut_recursive_func_0  #71 (line in Coconut source)
            except _coconut.NameError:  #71 (line in Coconut source)
                _coconut_tre_check_0 = False  #71 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #71 (line in Coconut source)
                (t,) = (resultTy(t),)  #71 (line in Coconut source)
                continue  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                return _coconut_tail_call_of(finalType)(resultTy(t))  #71 (line in Coconut source)
        return t  #71 (line in Coconut source)
        return None  #71 (line in Coconut source)


_coconut_recursive_func_0 = finalType  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalType)  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def typeOfValue(x: T.Any, tp: T.Any) -> TypeRep:  #74 (line in Coconut source)
    if tp is None:  #75 (line in Coconut source)
        return _coconut_tail_call_of(typeOf)(x)  #75 (line in Coconut source)
    return _coconut_tail_call_of(asTypeRep)(tp)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeOfValue)  #74 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #79 (line in Coconut source)

def mutiers(x: _coconut_typevar_A_0, tp: T.Any=None) -> Tiered[_coconut_typevar_A_0]:  #79 (line in Coconut source)
    """
    mutiers :: Mutable a => a -> [[a]]
    -- x itself, and then other values of its type, or functions that differ
    --  from it for more and more arguments. Its type is needed if it can't
    --  be told from x, or from a function's annotations. A type of its own
    --  can define __mutiers__
    """  #86 (line in Coconut source)
    return T.cast(T.Any, _mutiers(x, typeOfValue(x, tp)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mutiers)  #79 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def mutants(x: _coconut_typevar_A_1, tp: T.Any=None) -> T.Iterator[_coconut_typevar_A_1]:  #90 (line in Coconut source)
    """
    mutants :: Mutable a => a -> [a]
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(flattenT)(mutiers(x, tp))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mutants)  #90 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def mutiersEq(x: _coconut_typevar_A_2, tp: T.Any=None) -> Tiered[_coconut_typevar_A_2]:  #97 (line in Coconut source)
    """
    mutiersEq :: (Listable a, Eq a) => a -> [[a]]
    -- x, and then every other value of its type
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(_after)([x,], deleteT(x, tiers(typeFromRep(typeOfValue(x, tp)))))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mutiersEq)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _after(first: _coconut.typing.Sequence[T.Any], rest: Tiered[T.Any]) -> Tiered[T.Any]:  #105 (line in Coconut source)
    """A tier before others."""  #106 (line in Coconut source)
    return _coconut_tail_call_of(tiersFrom)(lambda n: first if n == 0 else rest.at(n - 1))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #105 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _mutiers(x: T.Any, t: TypeRep) -> Tiered[T.Any]:  #110 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_x_0 = x  #112 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__mutiers__"):  #112 (line in Coconut source)
            return method(_coconut_case_x_0, "__mutiers__")()  #112 (line in Coconut source)
        func = _coconut_sentinel  #113 (line in Coconut source)
        if isFunTy(t):  #113 (line in Coconut source)
            _coconut_where_arguments_0 = argumentTypes(t)  #118 (line in Coconut source)
            return mapT(  #114 (line in Coconut source)
                (lambda changes: Mutant(func, len(_coconut_where_arguments_0), changes) if changes else func),  #115 (line in Coconut source)
                _changes(lambda xs: applied(func, xs), (), _coconut_where_arguments_0, finalType(t)))  #116 (line in Coconut source)

        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_xs_0 = types = _coconut_sentinel  #119 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #119 (line in Coconut source)
            if types:  #119 (line in Coconut source)
                return mapT(tuple, products([_mutiers(x, t) for x, t in zip(_coconut_case_xs_0, types)]))  #120 (line in Coconut source)
        _coconut_case_x_1 = _coconut_case_t_0 = _coconut_sentinel  #121 (line in Coconut source)
        return mutiersEq(_coconut_case_x_1, _coconut_case_t_0)  #121 (line in Coconut source)


else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('0 x, t', {"x": 'T.Any', "t": 'TypeRep', "return": 'Tiered[T.Any]'})  #110 (line in Coconut source)
    def _mutiers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)
                if (defines)(x, "__mutiers__"):  #112 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mutiers__"))()  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_0 = False  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #113 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #113 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #113 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_1  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                func = _coconut_match_set_name_func  #113 (line in Coconut source)
                t = _coconut_match_set_name_t  #113 (line in Coconut source)
                if isFunTy(t):  #113 (line in Coconut source)

                    _coconut_where_arguments_0 = argumentTypes(t)  #118 (line in Coconut source)
                    return _coconut_tail_call_of(mapT)(  #114 (line in Coconut source)
                        (lambda changes: Mutant(func, len(_coconut_where_arguments_0), changes) if changes else func),  #115 (line in Coconut source)
                        _changes(lambda xs: applied(func, xs), (), _coconut_where_arguments_0, finalType(t)))  #116 (line in Coconut source)

                else:  #113 (line in Coconut source)
                    _coconut_match_check_0 = False  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep)):  #119 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == tuple):  #119 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_3[1]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #119 (line in Coconut source)
                        _coconut_match_check_0 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, TypeRep, 'TypeRep', 2, ())  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #119 (line in Coconut source)
                types = _coconut_match_set_name_types  #119 (line in Coconut source)
                if types:  #119 (line in Coconut source)

                    return _coconut_tail_call_of(mapT)(tuple, products([_mutiers(x, t) for x, t in zip(xs, types)]))  #120 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_0 = False  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #121 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #121 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_5  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)
                t = _coconut_match_set_name_t  #121 (line in Coconut source)

                return _coconut_tail_call_of(mutiersEq)(x, t)  #121 (line in Coconut source)



        if not _coconut_match_check_0:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mutiers', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #110 (line in Coconut source)




@_coconut_tco  #124 (line in Coconut source)
def _changes(  #124 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Tuple[T.Any, ...]], T.Any],  #125 (line in Coconut source)
    before: T.Tuple[T.Any, ...],  #126 (line in Coconut source)
    arguments: _coconut.typing.Sequence[TypeRep],  #127 (line in Coconut source)
    result: TypeRep  #128 (line in Coconut source)
    ) -> Tiered[Changes]:  #129 (line in Coconut source)
    """
    tiersMutantsOn :: (Eq a, Mutable b) => (a->b) -> [a] -> [[a->b]]
    -- what can be changed about a function for the arguments that begin with
    --  these, from nothing on
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(concatMapT)(  #135 (line in Coconut source)
        lambda xs: mapT(  #136 (line in Coconut source)
            _coconut_base_compose(flatten, (list, 0, False)),  #137 (line in Coconut source)
            products([  #138 (line in Coconut source)
                _changes_for(func, (*before, x), arguments[1:], result) for x in xs])),  #139 (line in Coconut source)
        setsOf(tiers(typeFromRep(arguments[0]))))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changes)  #124 (line in Coconut source)


if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _changes_for(func: _coconut.typing.Callable[[T.Tuple[T.Any, ...]], T.Any], args: T.Tuple[T.Any, ...], arguments: _coconut.typing.Sequence[TypeRep], result: TypeRep) -> Tiered[Changes]:  #146 (line in Coconut source)
        """
    mutationsFor :: Mutable b => (a->b) -> a -> [[(a,b)]]
    -- what can be changed for some arguments, other than nothing
    """  #146 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((arguments,)))  #157 (line in Coconut source)
        # (where the function fails, so do its mutants)
        if _coconut.isinstance(arguments, _coconut.abc.Sequence) and not _coconut.isinstance(arguments, (_coconut.str, _coconut.bytes)) and _coconut.len(arguments) == 0:  #159 (line in Coconut source)
            _coconut_where_got_0 = safe_call(func, args)  #162 (line in Coconut source)
            return (Tiered(lambda _: None) if _coconut_where_got_0.error is not None  #159 (line in Coconut source)
                else mapT(lambda y: [(args, y),], _tail(_mutiers(_coconut_where_got_0.result, result))))  #160 (line in Coconut source)

        return _tail(_changes(func, args, arguments, result))  #163 (line in Coconut source)


else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('0 func, args, arguments, result', {"func": '_coconut.typing.Callable[[T.Tuple[T.Any, ...]], T.Any]', "args": 'T.Tuple[T.Any, ...]', "arguments": '_coconut.typing.Sequence[TypeRep]', "result": 'TypeRep', "return": 'Tiered[Changes]'})  #146 (line in Coconut source)
    def _changes_for(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
        """
    mutationsFor :: Mutable b => (a->b) -> a -> [[(a,b)]]
    -- what can be changed for some arguments, other than nothing
    """  #146 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
        if not _coconut_match_check_1:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("func" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("result" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #157 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #157 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("result")  #157 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #157 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_7  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_match_check_1:  #157 (line in Coconut source)
                func = _coconut_match_set_name_func  #157 (line in Coconut source)
                args = _coconut_match_set_name_args  #157 (line in Coconut source)
                result = _coconut_match_set_name_result  #157 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #157 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, args, [], result)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)

                _coconut_where_got_0 = safe_call(func, args)  #162 (line in Coconut source)
                if _coconut_where_got_0.error is not None:  #159 (line in Coconut source)
                    return _coconut_tail_call_of(Tiered)(lambda _: None)  #159 (line in Coconut source)
                return _coconut_tail_call_of(mapT)(lambda y: [(args, y),], _tail(_mutiers(_coconut_where_got_0.result, result)))  #160 (line in Coconut source)


        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("arguments" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("result" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #163 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #163 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("arguments")  #163 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("result")  #163 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #163 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_9  #163 (line in Coconut source)
                _coconut_match_set_name_arguments = _coconut_match_temp_10  #163 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_11  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                func = _coconut_match_set_name_func  #163 (line in Coconut source)
                args = _coconut_match_set_name_args  #163 (line in Coconut source)
                arguments = _coconut_match_set_name_arguments  #163 (line in Coconut source)
                result = _coconut_match_set_name_result  #163 (line in Coconut source)

                return _coconut_tail_call_of(_tail)(_changes(func, args, arguments, result))  #163 (line in Coconut source)



        if _coconut_match_check_1 is False:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changes_for', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)




@_coconut_tco  #166 (line in Coconut source)
def _tail(xss: Tiered[T.Any]) -> Tiered[T.Any]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(tiersFrom)(lambda n: xss.at(n + 1))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tail)  #166 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "applied",  #170 (line in Coconut source)
    "argumentTypes",  #171 (line in Coconut source)
    "Changes",  #172 (line in Coconut source)
    "finalType",  #173 (line in Coconut source)
    "Mutant",  #174 (line in Coconut source)
    "mutants",  #175 (line in Coconut source)
    "mutiers",  #176 (line in Coconut source)
    "mutiersEq",  #177 (line in Coconut source)
    "typeOfValue"]  #178 (line in Coconut source)
