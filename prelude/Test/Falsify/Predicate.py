#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xed44b641

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/Falsify/Predicate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.Predicate: conditions that say what went wrong when they don't
hold.

    from prelude.Test.Falsify import assert_
    import prelude.Test.Falsify.Predicate as P

    assert_(P.eq(x=x, y=y))
    assert_(P.between(0, 100)(score=score))

A predicate is given its arguments one at a time, each with a name, which
failures are explained with. Given x=5 and y=10, P.eq fails with

    x /= y
    x: 5
    y: 10

A keyword argument gives each name and value, in order, or a pair does, for a
name that Python doesn't allow: P.eq(("length xs", len(xs)), ("n", n)). Haskell
writes this as P.eq .$ ("length xs", length xs) .$ ("n", n).

Predicates are made from others: P.on applies a function to both arguments,
and the failure then shows what it was applied to, and what it gave:

    P.on(P.eq, P.fn("even", even))(x=5, y=10)

    (even x) /= (even y)
    x     : 5
    y     : 10
    even x: False
    even y: True

With a function that's P.transparent, it only shows what it was applied to.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #36 (line in Coconut source)
    import typing as T  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    try:  #36 (line in Coconut source)
        T = _coconut.typing  #36 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #36 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #36 (line in Coconut source)

from prelude.base.num import odd as _odd  #38 (line in Coconut source)
from prelude.base.num import even as _even  #38 (line in Coconut source)
from prelude.base.show import show  #39 (line in Coconut source)
from prelude.base.types import Either  #40 (line in Coconut source)
from prelude.base.types import Left  #40 (line in Coconut source)
from prelude.base.types import Right  #40 (line in Coconut source)


# Expressions:


class _coconut_union_Expr(_coconut.union_base):  #46 (line in Coconut source)
    """
    data Expr
    -- what an argument is called: a variable, a function, or an application
    """  #50 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Var], _coconut.typing.Type[_App], _coconut.typing.Type[_Infix]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Expr]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('_Var', '_App', '_Infix')  #46 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Expr = _coconut.class_named(_coconut_py_str('Expr'))(_coconut_union_Expr)  #46 (line in Coconut source)
class _Var(_coconut_union_Expr, _coconut.NamedTuple("_Var", [("name", 'str')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('name',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        name: str  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #51 (line in Coconut source)
class _App(_coconut_union_Expr, _coconut.NamedTuple("_App", [("func", 'Expr'), ("arg", 'Expr')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        func: Expr  #52 (line in Coconut source)
        arg: Expr  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #52 (line in Coconut source)
class _Infix(_coconut_union_Expr, _coconut.NamedTuple("_Infix", [("op", 'str'), ("left", 'Expr'), ("right", 'Expr')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('op', 'left', 'right')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        op: str  #53 (line in Coconut source)
        left: Expr  #53 (line in Coconut source)
        right: Expr  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, left, right,) = _coconut.data_field_getters(3)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'left', 'right'))  #53 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    Expr: _coconut.typing.TypeAlias = _Var | _App | _Infix  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_Expr.__union_variants__ = (_Var, _App, _Infix)  #46 (line in Coconut source)
    _coconut_union_Expr.__union__ = _coconut_union_Expr  #46 (line in Coconut source)
    Expr = _coconut_union_Expr  #46 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def prettyExpr(e: Expr) -> str:  #56 (line in Coconut source)
    """
    prettyExpr :: Expr -> String
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(_pretty)(False, e)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyExpr)  #56 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    def _pretty(inside: bool, e: Expr) -> str:  #63 (line in Coconut source)
        """An expression, in parentheses if it has to be (and is more than a name)."""  #63 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #63 (line in Coconut source)
            if _coconut.isinstance(e, _Var):  #63 (line in Coconut source)
                pass  #63 (line in Coconut source)
            elif _coconut.isinstance(e, _App):  #63 (line in Coconut source)
                _coconut.match_unhandled(e)  #63 (line in Coconut source)
                if inside is True or inside is False:  #63 (line in Coconut source)
                    pass  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut.match_must_be_total(inside)  #63 (line in Coconut source)
            elif _coconut.isinstance(e, _Infix):  #63 (line in Coconut source)
                _coconut.match_unhandled(e)  #63 (line in Coconut source)
                if inside is True or inside is False:  #63 (line in Coconut source)
                    pass  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut.match_must_be_total(inside)  #63 (line in Coconut source)
            else:  #63 (line in Coconut source)
                _coconut.match_unhandled(e)  #63 (line in Coconut source)
                if inside is True:  #63 (line in Coconut source)
                    pass  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut.match_must_be_total(inside)  #63 (line in Coconut source)
        if _coconut.isinstance(e, _Var):  #66 (line in Coconut source)
            name = e.name  #66 (line in Coconut source)
            return name  #66 (line in Coconut source)
        if _coconut.isinstance(inside, _coconut.bool) and inside is True:  #67 (line in Coconut source)
            return "(" + _pretty(False, e) + ")"  #67 (line in Coconut source)
        if _coconut.isinstance(inside, _coconut.bool) and inside is False and _coconut.isinstance(e, _App):  #68 (line in Coconut source)
            _coconut_case_f_0 = e.func  #68 (line in Coconut source)
            _coconut_case_x_0 = e.arg  #68 (line in Coconut source)
            return _pretty(False, _coconut_case_f_0) + " " + _pretty(True, _coconut_case_x_0)  #68 (line in Coconut source)
        if _coconut.isinstance(inside, _coconut.bool) and inside is False and _coconut.isinstance(e, _Infix):  #69 (line in Coconut source)
            op = e.op  #69 (line in Coconut source)
            _coconut_case_x_1 = e.left  #69 (line in Coconut source)
            y = e.right  #69 (line in Coconut source)
            return f"{_pretty(True, _coconut_case_x_1)} {op} {_pretty(True, y)}"  #69 (line in Coconut source)


        # Functions:


        raise _coconut.NotImplementedError  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_match_params('1 inside, e', {"inside": 'bool', "e": 'Expr', "return": 'str'})  #63 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """An expression, in parentheses if it has to be (and is more than a name)."""  #63 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 2:  #66 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Var):  #66 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Var and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _Var, '_Var', 1)  #66 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[0]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                name = _coconut_match_set_name_name  #66 (line in Coconut source)

                return name  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                if _coconut_match_args[0] is True:  #67 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #67 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_2  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                e = _coconut_match_set_name_e  #67 (line in Coconut source)

                return "(" + _pretty(False, e) + ")"  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 2:  #68 (line in Coconut source)
                if _coconut_match_args[0] is False:  #68 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #68 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, _App):  #68 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _App and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, _App, '_App', 2)  #68 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #68 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_4[0]  #68 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[1]  #68 (line in Coconut source)
                            if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                f = _coconut_match_set_name_f  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)

                return _pretty(False, f) + " " + _pretty(True, x)  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 2:  #69 (line in Coconut source)
                if _coconut_match_args[0] is False:  #69 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #69 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, _Infix):  #69 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Infix and _coconut.len(_coconut_match_temp_5) == 3 else _coconut_match_data_fields(_coconut_match_temp_5, _Infix, '_Infix', 3)  #69 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #69 (line in Coconut source)
                            _coconut_match_set_name_op = _coconut_match_temp_6[0]  #69 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[1]  #69 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_6[2]  #69 (line in Coconut source)
                            if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                op = _coconut_match_set_name_op  #69 (line in Coconut source)
                x = _coconut_match_set_name_x  #69 (line in Coconut source)
                y = _coconut_match_set_name_y  #69 (line in Coconut source)

                return f"{_pretty(True, x)} {op} {_pretty(True, y)}"  #69 (line in Coconut source)






        if _coconut_match_check_0 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #75 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    class _coconut_data_fields_Fn(_coconut.typing.Tuple['_coconut.typing.Optional[str]', '_coconut.typing.Callable[[_coconut_typevar_B_0], str]', '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #75 (line in Coconut source)
        __match_args__ = ('name', 'render', 'func')  #75 (line in Coconut source)
        def __new__(cls, name: '_coconut.typing.Optional[str]', render: '_coconut.typing.Callable[[_coconut_typevar_B_0], str]', func: '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]'):  #75 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def name(self) -> '_coconut.typing.Optional[str]':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def render(self) -> '_coconut.typing.Callable[[_coconut_typevar_B_0], str]':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    class _coconut_data_fields_Fn(_coconut.NamedTuple("Fn", [("name", '_coconut.typing.Optional[str]'), ("render", '_coconut.typing.Callable[[_coconut_typevar_B_0], str]'), ("func", '_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #75 (line in Coconut source)
        __slots__ = ()  #75 (line in Coconut source)
class Fn(_coconut_data_fields_Fn[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #75 (line in Coconut source)
    """
    data Fn a b
    -- a function that an argument of a predicate goes through (without a name
    --  if failures shouldn't mention it)
    """  #80 (line in Coconut source)


    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('name', 'render', 'func')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #75 (line in Coconut source)
        render: _coconut.typing.Callable[[_coconut_typevar_B_0], str]  #75 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, render, func,) = _coconut.data_field_getters(3)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'render', 'func'))  #75 (line in Coconut source)

_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #83 (line in Coconut source)

def fn(name: str, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_B_1]) -> Fn[T.Any, _coconut_typevar_B_1]:  #83 (line in Coconut source)
    """
    fn :: Show b => (FnName, a -> b) -> Fn a b
    """  #86 (line in Coconut source)
    return Fn(name, show, func)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fn)  #83 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #90 (line in Coconut source)

def fnWith(name: str, render: _coconut.typing.Callable[[_coconut_typevar_B_2], str], func: _coconut.typing.Callable[[T.Any], _coconut_typevar_B_2]) -> Fn[T.Any, _coconut_typevar_B_2]:  #90 (line in Coconut source)
    """
    fnWith :: (FnName, b -> String, a -> b) -> Fn a b
    -- fn, with how to show what the function gives
    """  #94 (line in Coconut source)
    return Fn(name, render, func)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fnWith)  #90 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #98 (line in Coconut source)

def transparent(func: _coconut.typing.Callable[[T.Any], _coconut_typevar_B_3]) -> Fn[T.Any, _coconut_typevar_B_3]:  #98 (line in Coconut source)
    """
    transparent :: (a -> b) -> Fn a b
    -- a function that failures don't mention
    """  #102 (line in Coconut source)
    return Fn(None, show, func)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transparent)  #98 (line in Coconut source)


class _Input(_coconut.NamedTuple("_Input", [("expr", 'Expr'), ("rendered", 'str'), ("value", 'T.Any')])):  #106 (line in Coconut source)
    """An argument: what it's called, how it's shown, and what it is."""  #107 (line in Coconut source)


    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('expr', 'rendered', 'value')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        expr: Expr  #106 (line in Coconut source)
        rendered: str  #106 (line in Coconut source)
        value: T.Any  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expr, rendered, value,) = _coconut.data_field_getters(3)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expr', 'rendered', 'value'))  #106 (line in Coconut source)

if TYPE_CHECKING:  #110 (line in Coconut source)
    _Shown = _coconut.TypeAliasType("_Shown", '(_coconut.typing.Tuple[Expr, str])')  # type: _coconut.typing.TypeAlias  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    _Shown = _coconut_type_alias('_Shown', '(_coconut.typing.Tuple[Expr, str])', _coconut.globals())  #110 (line in Coconut source)



def _shown(x: _Input) -> _Shown:  #113 (line in Coconut source)
    return (x.expr, x.rendered)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #113 (line in Coconut source)


if TYPE_CHECKING:  #116 (line in Coconut source)
    def _applied(f: Fn[T.Any, T.Any], x: _Input) -> (_coconut.typing.Tuple[_Input, T.Tuple[_Shown, ...]]):  #116 (line in Coconut source)
        """What a function gives for an argument, and what of the argument is to be shown."""  #116 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #116 (line in Coconut source)
            if _coconut.isinstance(f, Fn):  #116 (line in Coconut source)
                pass  #116 (line in Coconut source)
            else:  #116 (line in Coconut source)
                _coconut.match_must_be_total(f)  #116 (line in Coconut source)
        if _coconut.isinstance(f, Fn) and f.name is None and _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_func_0 = f.func  #119 (line in Coconut source)
            return (x._replace(value=_coconut_case_func_0(x.value)), ())  #119 (line in Coconut source)
        if _coconut.isinstance(f, Fn):  #120 (line in Coconut source)
            name = _coconut_sentinel  #120 (line in Coconut source)
            render = f.render  #120 (line in Coconut source)
            _coconut_case_func_1 = f.func  #120 (line in Coconut source)
            y = _coconut_case_func_1(x.value)  #121 (line in Coconut source)
            return (_Input(_App(_Var(name), x.expr), render(y), y), (_shown(x),))  #122 (line in Coconut source)


        # Predicates:


        #: type Err = String
        raise _coconut.NotImplementedError  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    @_coconut_match_params('1 f, x', {"f": 'Fn[T.Any, T.Any]', "x": '_Input', "return": '(_coconut.typing.Tuple[_Input, T.Tuple[_Shown, ...]])'})  #116 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """What a function gives for an argument, and what of the argument is to be shown."""  #116 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #116 (line in Coconut source)
        if not _coconut_match_check_1:  #119 (line in Coconut source)
            if not TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Fn)) if 1 <= _coconut_match_args_len <= 2 else False  #119 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #119 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, Fn)):  #119 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Fn and _coconut.len(_coconut_match_temp_7) == 3 else _coconut_match_data_fields(_coconut_match_temp_7, Fn, 'Fn', 3)  #119 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #119 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[0] is None):  #119 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_9[2]  #119 (line in Coconut source)
                            if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                _coconut_match_check_1 = True  #119 (line in Coconut source)
                if _coconut_match_check_1:  #119 (line in Coconut source)
                    func = _coconut_match_set_name_func  #119 (line in Coconut source)
                    x = _coconut_match_set_name_x  #119 (line in Coconut source)

                    return (x._replace(value=func(x.value)), ())  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #120 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #120 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, Fn)):  #120 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Fn and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, Fn, 'Fn', 3)  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #120 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #120 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_12[0]  #120 (line in Coconut source)
                            _coconut_match_set_name_render = _coconut_match_temp_12[1]  #120 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_12[2]  #120 (line in Coconut source)
                            if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                _coconut_match_check_1 = True  #120 (line in Coconut source)
                if _coconut_match_check_1:  #120 (line in Coconut source)
                    name = _coconut_match_set_name_name  #120 (line in Coconut source)
                    render = _coconut_match_set_name_render  #120 (line in Coconut source)
                    func = _coconut_match_set_name_func  #120 (line in Coconut source)
                    x = _coconut_match_set_name_x  #120 (line in Coconut source)

                    y = func(x.value)  #121 (line in Coconut source)
                    return (_Input(_App(_Var(name), x.expr), render(y), y), (_shown(x),))  #122 (line in Coconut source)







        if _coconut_match_check_1 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _applied', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




if TYPE_CHECKING:  #129 (line in Coconut source)
    Err = _coconut.TypeAliasType("Err", 'str')  # type: _coconut.typing.TypeAlias  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    Err = _coconut_type_alias('Err', 'str', _coconut.globals())  #129 (line in Coconut source)


if TYPE_CHECKING:  #131 (line in Coconut source)
    _Inputs = _coconut.TypeAliasType("_Inputs", 'T.Tuple[_Input, ...]')  # type: _coconut.typing.TypeAlias  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    _Inputs = _coconut_type_alias('_Inputs', 'T.Tuple[_Input, ...]', _coconut.globals())  #131 (line in Coconut source)



class _coconut_union_Predicate(_coconut.union_base):  #134 (line in Coconut source)
    """
    data Predicate :: [Type] -> Type
    -- a condition on some number of arguments. Two joined with + (or <>) both
    --  have to hold.
    """  #139 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    if TYPE_CHECKING:  #134 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Prim], _coconut.typing.Type[_Pass], _coconut.typing.Type[_Fail], _coconut.typing.Type[_Both], _coconut.typing.Type[_Lam], _coconut.typing.Type[_At], _coconut.typing.Type[_Dot], _coconut.typing.Type[_Split], _coconut.typing.Type[_Flip], _coconut.typing.Type[_Choose], _coconut.typing.Type[_Const]], ...]]'  #134 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Predicate]]'  #134 (line in Coconut source)
    else:  #134 (line in Coconut source)
        _coconut_union_variants = ('_Prim', '_Pass', '_Fail', '_Both', '_Lam', '_At', '_Dot', '_Split', '_Flip', '_Choose', '_Const')  #134 (line in Coconut source)

    def __call__(self: Predicate, *args: (_coconut.typing.Tuple[str, T.Any]), **named: T.Any) -> Predicate:  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
        """The predicate with values for its next arguments, each with its name."""  #153 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_lambda_0 = (lambda p, _coconut_lambda_arg_1: ([(at(p, name, show(x), x)) for [name, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #155 (line in Coconut source)
        else:  #154 (line in Coconut source)
            @_coconut_tco  #154 (line in Coconut source)
            @_coconut_match_params('2 p, _coconut_match_arg_1')  #154 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
                if TYPE_CHECKING:  #154 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut.unmatched  #154 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut.unmatched  #154 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #154 (line in Coconut source)
                    p = _coconut.unmatched  #155 (line in Coconut source)
                    name = _coconut.unmatched  #155 (line in Coconut source)
                    x = _coconut.unmatched  #155 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #154 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #154 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs)):  #154 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (p, (name, x))', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #154 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #154 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (p, (name, x))', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_13[0]  #154 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13[1]  #154 (line in Coconut source)
                if _coconut_match_kwargs:  #154 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (p, (name, x))', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)
                p = _coconut_match_set_name_p  #154 (line in Coconut source)
                name = _coconut_match_set_name_name  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #154 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (p, (name, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)
                return _coconut_tail_call_of(at)(p, name, show(x), x)  #155 (line in Coconut source)

        return reduce(  #154 (line in Coconut source)
            (((lambda p, _coconut_lambda_arg_1: ([(at(p, name, show(x), x)) for [name, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #155 (line in Coconut source)
            (_coconut_eager_thunk(lambda: args), lambda: named.items()))),  #156 (line in Coconut source)
            T.cast(Predicate, self))  #157 (line in Coconut source)


    def __mappend__(self: Predicate, other: Predicate) -> Predicate:  # pyright: ignore[reportGeneralTypeIssues]  #160 (line in Coconut source)
        return _Both(self, other)  #160 (line in Coconut source)


    def __add__(self: Predicate, other: Predicate) -> Predicate:  # type: ignore[override]  # pyright: ignore[reportGeneralTypeIssues]  #162 (line in Coconut source)
        return _Both(self, other)  # type: ignore[override]  #162 (line in Coconut source)


    @staticmethod  #164 (line in Coconut source)
    def __mempty__() -> Predicate:  #165 (line in Coconut source)
        return _Pass()  #165 (line in Coconut source)


    #: pass :: Predicate xs
    #: -- always holds

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #134 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Predicate = _coconut.class_named(_coconut_py_str('Predicate'))(_coconut_union_Predicate)  #134 (line in Coconut source)
class _Prim(_coconut_union_Predicate, _coconut.NamedTuple("_Prim", [("pred", '_coconut.typing.Callable[..., bool]'), ("explain", '_coconut.typing.Callable[..., Err]')]), _coconut.union_variant):  #140 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('pred', 'explain')  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        pred: _coconut.typing.Callable[..., bool]  #140 (line in Coconut source)
        explain: _coconut.typing.Callable[..., Err]  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pred, explain,) = _coconut.data_field_getters(2)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pred', 'explain'))  #140 (line in Coconut source)
class _Pass(_coconut_union_Predicate, _coconut.collections.namedtuple("_Pass", ()), _coconut.union_variant):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ()  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)

class _Fail(_coconut_union_Predicate, _coconut.NamedTuple("_Fail", [("err", 'Err')]), _coconut.union_variant):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('err',)  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        err: Err  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err,) = _coconut.data_field_getters(1)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err',))  #142 (line in Coconut source)
class _Both(_coconut_union_Predicate, _coconut.NamedTuple("_Both", [("first", 'Predicate'), ("second", 'Predicate')]), _coconut.union_variant):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('first', 'second')  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        first: Predicate  #143 (line in Coconut source)
        second: Predicate  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #143 (line in Coconut source)
class _Lam(_coconut_union_Predicate, _coconut.NamedTuple("_Lam", [("func", '_coconut.typing.Callable[[_Input], Predicate]')]), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('func',)  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        func: _coconut.typing.Callable[[_Input], Predicate]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #144 (line in Coconut source)
class _At(_coconut_union_Predicate, _coconut.NamedTuple("_At", [("pred", 'Predicate'), ("arg", '_Input')]), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('pred', 'arg')  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        pred: Predicate  #145 (line in Coconut source)
        arg: _Input  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pred, arg,) = _coconut.data_field_getters(2)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pred', 'arg'))  #145 (line in Coconut source)
class _Dot(_coconut_union_Predicate, _coconut.NamedTuple("_Dot", [("pred", 'Predicate'), ("func", 'Fn[T.Any, T.Any]')]), _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('pred', 'func')  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        pred: Predicate  #146 (line in Coconut source)
        func: Fn[T.Any, T.Any]  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pred, func,) = _coconut.data_field_getters(2)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pred', 'func'))  #146 (line in Coconut source)
class _Split(_coconut_union_Predicate, _coconut.NamedTuple("_Split", [("pred", 'Predicate'), ("funcs", '(_coconut.typing.Tuple[Fn[T.Any, T.Any], Fn[T.Any, T.Any]])')]), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('pred', 'funcs')  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        pred: Predicate  #147 (line in Coconut source)
        funcs: (_coconut.typing.Tuple[Fn[T.Any, T.Any], Fn[T.Any, T.Any]])  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pred, funcs,) = _coconut.data_field_getters(2)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pred', 'funcs'))  #147 (line in Coconut source)
class _Flip(_coconut_union_Predicate, _coconut.NamedTuple("_Flip", [("pred", 'Predicate')]), _coconut.union_variant):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('pred',)  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        pred: Predicate  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pred,) = _coconut.data_field_getters(1)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pred',))  #148 (line in Coconut source)
class _Choose(_coconut_union_Predicate, _coconut.NamedTuple("_Choose", [("left", 'Predicate'), ("right", 'Predicate')]), _coconut.union_variant):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('left', 'right')  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        left: Predicate  #149 (line in Coconut source)
        right: Predicate  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #149 (line in Coconut source)
class _Const(_coconut_union_Predicate, _coconut.NamedTuple("_Const", [("pred", 'Predicate')]), _coconut.union_variant):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('pred',)  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        pred: Predicate  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pred,) = _coconut.data_field_getters(1)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pred',))  #150 (line in Coconut source)
if TYPE_CHECKING:  #134 (line in Coconut source)
    Predicate: _coconut.typing.TypeAlias = _Prim | _Pass | _Fail | _Both | _Lam | _At | _Dot | _Split | _Flip | _Choose | _Const  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    _coconut_union_Predicate.__union_variants__ = (_Prim, _Pass, _Fail, _Both, _Lam, _At, _Dot, _Split, _Flip, _Choose, _Const)  #134 (line in Coconut source)
    _coconut_union_Predicate.__union__ = _coconut_union_Predicate  #134 (line in Coconut source)
    Predicate = _coconut_union_Predicate  #134 (line in Coconut source)

pass_: Predicate = _Pass()  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


def fail(err: Err) -> Predicate:  #173 (line in Coconut source)
    """
    fail :: Err -> Predicate xs
    -- never holds
    """  #177 (line in Coconut source)
    return _Fail(err)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #173 (line in Coconut source)


def unary(pred: _coconut.typing.Callable[[T.Any], bool], explain: _coconut.typing.Callable[[Expr], Err]) -> Predicate:  #181 (line in Coconut source)
    """
    unary :: (a -> Bool) -> (Expr -> Err) -> Predicate '[a]
    -- explain gives the failure, from what the argument is called (see
    --  prettyExpr)
    """  #186 (line in Coconut source)
    return _Prim(pred, explain)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unary)  #181 (line in Coconut source)


def binary(pred: _coconut.typing.Callable[[T.Any, T.Any], bool], explain: _coconut.typing.Callable[[Expr, Expr], Err]) -> Predicate:  #190 (line in Coconut source)
    """
    binary :: (a -> b -> Bool) -> (Expr -> Expr -> Err) -> Predicate [a, b]
    """  #193 (line in Coconut source)
    return _Prim(pred, explain)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binary)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def satisfies(name: str, pred: _coconut.typing.Callable[[T.Any], bool]) -> Predicate:  #197 (line in Coconut source)
    """
    satisfies :: (FnName, a -> Bool) -> Predicate '[a]
    -- fails with "not (name x)"
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(unary)(pred, lambda x: prettyExpr(_App(_Var("not"), _App(_Var(name), x))))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfies)  #197 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def relatedBy(name: str, pred: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> Predicate:  #205 (line in Coconut source)
    """
    relatedBy :: (FnName, a -> b -> Bool) -> Predicate [a, b]
    -- fails with "not (name x y)"
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(binary)(  #210 (line in Coconut source)
        pred, lambda x, y: prettyExpr(_App(_Var("not"), _App(_App(_Var(name), x), y))))  #211 (line in Coconut source)


# Combinators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relatedBy)  #205 (line in Coconut source)


def dot(p: Predicate, f: Fn[T.Any, T.Any]) -> Predicate:  #218 (line in Coconut source)
    """
    dot :: Predicate (x : xs) -> Fn y x -> Predicate (y : xs)
    -- applies f to the first argument
    """  #222 (line in Coconut source)
    return _Dot(p, f)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #218 (line in Coconut source)


def split(p: Predicate, fs: (_coconut.typing.Tuple[Fn[T.Any, T.Any], Fn[T.Any, T.Any]])) -> Predicate:  #226 (line in Coconut source)
    """
    split :: Predicate (x' : y' : xs) -> (Fn x x', Fn y y') -> Predicate (x : y : xs)
    -- applies a function to each of the first two arguments
    """  #230 (line in Coconut source)
    return _Split(p, fs)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #226 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def on(p: Predicate, f: Fn[T.Any, T.Any]) -> Predicate:  #234 (line in Coconut source)
    """
    on :: Predicate (x : x : xs) -> Fn y x -> Predicate (y : y : xs)
    -- applies f to both of the first two arguments
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(split)(p, (f, f))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(on)  #234 (line in Coconut source)


def flip(p: Predicate) -> Predicate:  #242 (line in Coconut source)
    """
    flip :: Predicate (x : y : zs) -> Predicate (y : x : zs)
    """  #245 (line in Coconut source)
    return _Flip(p)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flip)  #242 (line in Coconut source)


def matchEither(left: Predicate, right: Predicate) -> Predicate:  #249 (line in Coconut source)
    """
    matchEither :: Predicate (a : xs) -> Predicate (b : xs) -> Predicate (Either a b : xs)
    """  #252 (line in Coconut source)
    return _Choose(left, right)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchEither)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def matchBool(true: Predicate, false: Predicate) -> Predicate:  #256 (line in Coconut source)
    """
    matchBool :: Predicate xs -> Predicate xs -> Predicate (Bool : xs)
    -- which of the two has to hold for the other arguments
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of((dot))(matchEither(_Const(true), _Const(false)), transparent(  #261 (line in Coconut source)
        lambda b: Left(()) if b else Right(())))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchBool)  #256 (line in Coconut source)


def lam(func: _coconut.typing.Callable[[T.Any], Predicate]) -> Predicate:  #266 (line in Coconut source)
    """
    lam :: (x -> Predicate xs) -> Predicate (x : xs)
    -- a predicate that depends on its first argument's value, for writing
    --  predicates of several arguments with pass_ and fail
    """  #271 (line in Coconut source)
    return _Lam(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")), (func, 0, False)))  #272 (line in Coconut source)


# Evaluation:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lam)  #266 (line in Coconut source)


class _Failure(_coconut.NamedTuple("_Failure", [("err", 'Err'), ("inputs", 'T.Tuple[_Shown, ...]')])):  #278 (line in Coconut source)
    """What went wrong, and for which arguments."""  #279 (line in Coconut source)


    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ('err', 'inputs')  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        err: Err  #278 (line in Coconut source)
        inputs: T.Tuple[_Shown, ...]  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err, inputs,) = _coconut.data_field_getters(2)  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err', 'inputs'))  #278 (line in Coconut source)

if TYPE_CHECKING:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def _failure(p: Predicate, xs: _Inputs) -> _coconut.typing.Optional[_Failure]:  #282 (line in Coconut source)
        """Why a predicate doesn't hold, or None if it does."""  #282 (line in Coconut source)

        if _coconut.isinstance(p, _Prim):  #285 (line in Coconut source)
            pred = p.pred  #285 (line in Coconut source)
            explain = p.explain  #285 (line in Coconut source)
            return (None if pred(*map(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")), xs))  #286 (line in Coconut source)
                else _Failure(explain(*map(((lambda _coconut_obj: _coconut_obj.expr) if TYPE_CHECKING else _coconut.operator.attrgetter("expr")), xs)), tuple(map(_shown, xs))))  #287 (line in Coconut source)
        if _coconut.isinstance(p, _Pass):  #289 (line in Coconut source)
            return None  #289 (line in Coconut source)
        if _coconut.isinstance(p, _Fail):  #290 (line in Coconut source)
            err = p.err  #290 (line in Coconut source)
            return _Failure(err, tuple(map(_shown, xs)))  #290 (line in Coconut source)
        if _coconut.isinstance(p, _Both):  #291 (line in Coconut source)
            _coconut_case_p_0 = p.first  #291 (line in Coconut source)
            q = p.second  #291 (line in Coconut source)
            return (_failure(q, xs) if (__coconut_none_coalesce_0__ := _failure(_coconut_case_p_0, xs)) is None else __coconut_none_coalesce_0__)  #291 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #292 (line in Coconut source)
        _coconut_case_item_0 = xs  #292 (line in Coconut source)
        if _coconut.isinstance(p, _Lam) and _coconut.bool():  #292 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #292 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #292 (line in Coconut source)
            func = p.func  #292 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(_coconut_case_item_0)[1:]  #292 (line in Coconut source)
            return _with_inputs((_shown(_coconut_case_x_2),), _failure(func(_coconut_case_x_2), tuple(_coconut_case_xs_0)))  #292 (line in Coconut source)
        if _coconut.isinstance(p, _At):  #293 (line in Coconut source)
            _coconut_case_p_1 = p.pred  #293 (line in Coconut source)
            _coconut_case_x_3 = p.arg  #293 (line in Coconut source)
            return _failure(_coconut_case_p_1, (_coconut_case_x_3, *xs))  #293 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #294 (line in Coconut source)
        _coconut_case_item_1 = xs  #294 (line in Coconut source)
        if _coconut.isinstance(p, _Dot) and _coconut.bool():  #294 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #294 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #294 (line in Coconut source)
            _coconut_case_p_2 = p.pred  #294 (line in Coconut source)
            _coconut_case_f_1 = p.func  #294 (line in Coconut source)
            _coconut_case_x_4 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #294 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.list(_coconut_case_item_1)[1:]  #294 (line in Coconut source)
            _coconut_case_y_0, shown = _applied(_coconut_case_f_1, _coconut_case_x_4)  #295 (line in Coconut source)
            return _with_inputs(shown, _failure(_coconut_case_p_2, (_coconut_case_y_0, *_coconut_case_xs_1)))  #296 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #297 (line in Coconut source)
        _coconut_case_item_2 = xs  #297 (line in Coconut source)
        if _coconut.isinstance(p, _Split) and _coconut.isinstance(p.funcs, _coconut.abc.Sequence) and not _coconut.isinstance(p.funcs, (_coconut.str, _coconut.bytes)) and _coconut.len(p.funcs) == 2 and _coconut.bool():  #297 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #297 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) >= 2  #297 (line in Coconut source)
            _coconut_case_p_3 = p.pred  #297 (line in Coconut source)
            _coconut_case_f_2 = p.funcs[0]  # pyright: ignore[reportGeneralTypeIssues]  #297 (line in Coconut source)
            g = p.funcs[1]  # pyright: ignore[reportGeneralTypeIssues]  #297 (line in Coconut source)
            _coconut_case_x_5 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #297 (line in Coconut source)
            _coconut_case_y_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #297 (line in Coconut source)
            _coconut_case_xs_2 = _coconut.list(_coconut_case_item_2)[2:]  #297 (line in Coconut source)
            fx, shown_x = _applied(_coconut_case_f_2, _coconut_case_x_5)  #298 (line in Coconut source)
            gy, shown_y = _applied(g, _coconut_case_y_1)  #299 (line in Coconut source)
            return _with_inputs(shown_x + shown_y, _failure(_coconut_case_p_3, (fx, gy, *_coconut_case_xs_2)))  #300 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #301 (line in Coconut source)
        _coconut_case_item_3 = xs  #301 (line in Coconut source)
        if _coconut.isinstance(p, _Flip) and _coconut.bool():  #301 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #301 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 2  #301 (line in Coconut source)
            _coconut_case_p_4 = p.pred  #301 (line in Coconut source)
            _coconut_case_x_6 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #301 (line in Coconut source)
            _coconut_case_y_2 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #301 (line in Coconut source)
            _coconut_case_xs_3 = _coconut.list(_coconut_case_item_3)[2:]  #301 (line in Coconut source)
            return _failure(_coconut_case_p_4, (_coconut_case_y_2, _coconut_case_x_6, *_coconut_case_xs_3))  #301 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #302 (line in Coconut source)
        _coconut_case_item_4 = xs  #302 (line in Coconut source)
        if _coconut.isinstance(p, _Choose) and _coconut.bool():  #302 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #302 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) >= 1  #302 (line in Coconut source)
            l = p.left  #302 (line in Coconut source)
            r = p.right  #302 (line in Coconut source)
            _coconut_case_x_7 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #302 (line in Coconut source)
            _coconut_case_xs_4 = _coconut.list(_coconut_case_item_4)[1:]  #302 (line in Coconut source)
            return _with_inputs(  #302 (line in Coconut source)
                (_shown(_coconut_case_x_7),),  #303 (line in Coconut source)
                _failure(  #304 (line in Coconut source)
                    l if (isinstance)(_coconut_case_x_7.value, Left) else r, (_coconut_case_x_7._replace(value=_coconut_case_x_7.value.x), *_coconut_case_xs_4)))  #305 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #308 (line in Coconut source)
        _coconut_case_item_5 = xs  #308 (line in Coconut source)
        if _coconut.isinstance(p, _Const) and _coconut.bool():  #308 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #308 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) >= 1  #308 (line in Coconut source)
            _coconut_case_p_5 = p.pred  #308 (line in Coconut source)
            _coconut_case_xs_5 = _coconut.list(_coconut_case_item_5)[1:]  #308 (line in Coconut source)
            return _failure(_coconut_case_p_5, tuple(_coconut_case_xs_5))  #308 (line in Coconut source)
        raise TypeError("a predicate without all of its arguments")  #310 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('1 p, xs', {"p": 'Predicate', "xs": '_Inputs', "return": '_coconut.typing.Optional[_Failure]'})  #282 (line in Coconut source)
    def _failure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """Why a predicate doesn't hold, or None if it does."""  #282 (line in Coconut source)
        while True:  #282 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #282 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

            _coconut_match_iterators_0 = _coconut_match_iterators()  #282 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
            if not _coconut_match_check_2:  #285 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #285 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #285 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, _Prim):  #285 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Prim and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, _Prim, '_Prim', 2)  #285 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_15  #285 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #285 (line in Coconut source)
                            _coconut_match_set_name_pred = _coconut_match_temp_16[0]  #285 (line in Coconut source)
                            _coconut_match_set_name_explain = _coconut_match_temp_16[1]  #285 (line in Coconut source)
                            if not _coconut_match_kwargs:  #285 (line in Coconut source)
                                _coconut_match_check_2 = True  #285 (line in Coconut source)
                if _coconut_match_check_2:  #285 (line in Coconut source)
                    pred = _coconut_match_set_name_pred  #285 (line in Coconut source)
                    explain = _coconut_match_set_name_explain  #285 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #285 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #285 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #285 (line in Coconut source)

                    return (None if pred(*map(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")), xs))  #286 (line in Coconut source)
                        else _Failure(explain(*map(((lambda _coconut_obj: _coconut_obj.expr) if TYPE_CHECKING else _coconut.operator.attrgetter("expr")), xs)), tuple(map(_shown, xs))))  #287 (line in Coconut source)

            if not _coconut_match_check_2:  #289 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #289 (line in Coconut source)
                if _coconut_match_args_len == 2:  #289 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #289 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Pass):  #289 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Pass and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, _Pass, '_Pass', 0)  #289 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #289 (line in Coconut source)
                            if not _coconut_match_kwargs:  #289 (line in Coconut source)
                                _coconut_match_check_2 = True  #289 (line in Coconut source)
                if _coconut_match_check_2:  #289 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #289 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #289 (line in Coconut source)

                    return None  #289 (line in Coconut source)

            if not _coconut_match_check_2:  #290 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #290 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #290 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Fail):  #290 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Fail and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, _Fail, '_Fail', 1)  #290 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_20  #290 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #290 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_21[0]  #290 (line in Coconut source)
                            if not _coconut_match_kwargs:  #290 (line in Coconut source)
                                _coconut_match_check_2 = True  #290 (line in Coconut source)
                if _coconut_match_check_2:  #290 (line in Coconut source)
                    err = _coconut_match_set_name_err  #290 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #290 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #290 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #290 (line in Coconut source)

                    return _Failure(err, tuple(map(_shown, xs)))  #290 (line in Coconut source)

            if not _coconut_match_check_2:  #291 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #291 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #291 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, _Both):  #291 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Both and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, _Both, '_Both', 2)  #291 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_23  #291 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #291 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_24[0]  #291 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_24[1]  #291 (line in Coconut source)
                            if not _coconut_match_kwargs:  #291 (line in Coconut source)
                                _coconut_match_check_2 = True  #291 (line in Coconut source)
                if _coconut_match_check_2:  #291 (line in Coconut source)
                    p = _coconut_match_set_name_p  #291 (line in Coconut source)
                    q = _coconut_match_set_name_q  #291 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #291 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #291 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #291 (line in Coconut source)

                    if (__coconut_none_coalesce_0__ := _failure(p, xs)) is None:  #291 (line in Coconut source)
                        try:  #291 (line in Coconut source)
                            _coconut_tre_check_0 = _failure is _coconut_recursive_func_0  #291 (line in Coconut source)
                        except _coconut.NameError:  #291 (line in Coconut source)
                            _coconut_tre_check_0 = False  #291 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #291 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (q, xs,), {}  #291 (line in Coconut source)
                            continue  #291 (line in Coconut source)
                        else:  #291 (line in Coconut source)
                            return _coconut_tail_call_of(_failure)(q, xs)  #291 (line in Coconut source)
                    return __coconut_none_coalesce_0__  #291 (line in Coconut source)

            if not _coconut_match_check_2:  #292 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #292 (line in Coconut source)
                if _coconut_match_args_len == 2:  #292 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #292 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[0]  #292 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #292 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_25, _Lam)) and (_coconut.len(_coconut_match_temp_26) >= 1):  #292 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Lam and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, _Lam, '_Lam', 1)  #292 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #292 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #292 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_27[0]  #292 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut_match_temp_26[1:]  #292 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_28  #292 (line in Coconut source)
                                if not _coconut_match_kwargs:  #292 (line in Coconut source)
                                    _coconut_match_check_2 = True  #292 (line in Coconut source)
                if _coconut_match_check_2:  #292 (line in Coconut source)
                    func = _coconut_match_set_name_func  #292 (line in Coconut source)
                    x = _coconut_match_set_name_x  #292 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #292 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #292 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #292 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #292 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Lam(func), (x, *xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)

                    return _coconut_tail_call_of(_with_inputs)((_shown(x),), _failure(func(x), tuple(xs)))  #292 (line in Coconut source)

            if not _coconut_match_check_2:  #293 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #293 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #293 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #293 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, _At):  #293 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is _At and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, _At, '_At', 2)  #293 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_30  #293 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #293 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_31[0]  #293 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[1]  #293 (line in Coconut source)
                            if not _coconut_match_kwargs:  #293 (line in Coconut source)
                                _coconut_match_check_2 = True  #293 (line in Coconut source)
                if _coconut_match_check_2:  #293 (line in Coconut source)
                    p = _coconut_match_set_name_p  #293 (line in Coconut source)
                    x = _coconut_match_set_name_x  #293 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #293 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #293 (line in Coconut source)
                        xs, = _coconut_match_iterators_0.finish((0,), xs)  #293 (line in Coconut source)

                    try:  #293 (line in Coconut source)
                        _coconut_tre_check_0 = _failure is _coconut_recursive_func_0  #293 (line in Coconut source)
                    except _coconut.NameError:  #293 (line in Coconut source)
                        _coconut_tre_check_0 = False  #293 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #293 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (p, (x, *xs),), {}  #293 (line in Coconut source)
                        continue  #293 (line in Coconut source)
                    else:  #293 (line in Coconut source)
                        return _coconut_tail_call_of(_failure)(p, (x, *xs))  #293 (line in Coconut source)


            if not _coconut_match_check_2:  #294 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #294 (line in Coconut source)
                if _coconut_match_args_len == 2:  #294 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #294 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[0]  #294 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #294 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_32, _Dot)) and (_coconut.len(_coconut_match_temp_33) >= 1):  #294 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _Dot and _coconut.len(_coconut_match_temp_32) == 2 else _coconut_match_data_fields(_coconut_match_temp_32, _Dot, '_Dot', 2)  #294 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_33[0]  #294 (line in Coconut source)
                            if _coconut_match_temp_34 is not None:  #294 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_34[0]  #294 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_34[1]  #294 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_match_temp_33[1:]  #294 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_35  #294 (line in Coconut source)
                                if not _coconut_match_kwargs:  #294 (line in Coconut source)
                                    _coconut_match_check_2 = True  #294 (line in Coconut source)
                if _coconut_match_check_2:  #294 (line in Coconut source)
                    p = _coconut_match_set_name_p  #294 (line in Coconut source)
                    f = _coconut_match_set_name_f  #294 (line in Coconut source)
                    x = _coconut_match_set_name_x  #294 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #294 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #294 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #294 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #294 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Dot(p, f), (x, *xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #294 (line in Coconut source)

                    y, shown = _applied(f, x)  #295 (line in Coconut source)
                    return _coconut_tail_call_of(_with_inputs)(shown, _failure(p, (y, *xs)))  #296 (line in Coconut source)

            if not _coconut_match_check_2:  #297 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #297 (line in Coconut source)
                if _coconut_match_args_len == 2:  #297 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #297 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_args[0]  #297 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #297 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_36, _Split)) and (_coconut.len(_coconut_match_temp_37) >= 2):  #297 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _Split and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, _Split, '_Split', 2)  #297 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_37[0]  #297 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_37[1]  #297 (line in Coconut source)
                            if _coconut_match_temp_38 is not None:  #297 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_38[0]  #297 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_temp_38[1]  #297 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut_match_temp_37[2:]  #297 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_39, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_39) == 2):  #297 (line in Coconut source)
                                    _coconut_match_set_name_f = _coconut_match_temp_39[0]  #297 (line in Coconut source)
                                    _coconut_match_set_name_g = _coconut_match_temp_39[1]  #297 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_40  #297 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #297 (line in Coconut source)
                                        _coconut_match_check_2 = True  #297 (line in Coconut source)
                if _coconut_match_check_2:  #297 (line in Coconut source)
                    p = _coconut_match_set_name_p  #297 (line in Coconut source)
                    f = _coconut_match_set_name_f  #297 (line in Coconut source)
                    g = _coconut_match_set_name_g  #297 (line in Coconut source)
                    x = _coconut_match_set_name_x  #297 (line in Coconut source)
                    y = _coconut_match_set_name_y  #297 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #297 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #297 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #297 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #297 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Split(p, (f, g)), (x, y, *xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #297 (line in Coconut source)

                    fx, shown_x = _applied(f, x)  #298 (line in Coconut source)
                    gy, shown_y = _applied(g, y)  #299 (line in Coconut source)
                    return _coconut_tail_call_of(_with_inputs)(shown_x + shown_y, _failure(p, (fx, gy, *xs)))  #300 (line in Coconut source)

            if not _coconut_match_check_2:  #301 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #301 (line in Coconut source)
                if _coconut_match_args_len == 2:  #301 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #301 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_args[0]  #301 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #301 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_41, _Flip)) and (_coconut.len(_coconut_match_temp_42) >= 2):  #301 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is _Flip and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, _Flip, '_Flip', 1)  #301 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_42[0]  #301 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_42[1]  #301 (line in Coconut source)
                            if _coconut_match_temp_43 is not None:  #301 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_43[0]  #301 (line in Coconut source)
                                _coconut_match_temp_44 = _coconut_match_temp_42[2:]  #301 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_44  #301 (line in Coconut source)
                                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                                    _coconut_match_check_2 = True  #301 (line in Coconut source)
                if _coconut_match_check_2:  #301 (line in Coconut source)
                    p = _coconut_match_set_name_p  #301 (line in Coconut source)
                    x = _coconut_match_set_name_x  #301 (line in Coconut source)
                    y = _coconut_match_set_name_y  #301 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #301 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #301 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #301 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #301 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Flip(p), (x, y, *xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #301 (line in Coconut source)

                    try:  #301 (line in Coconut source)
                        _coconut_tre_check_0 = _failure is _coconut_recursive_func_0  #301 (line in Coconut source)
                    except _coconut.NameError:  #301 (line in Coconut source)
                        _coconut_tre_check_0 = False  #301 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #301 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (p, (y, x, *xs),), {}  #301 (line in Coconut source)
                        continue  #301 (line in Coconut source)
                    else:  #301 (line in Coconut source)
                        return _coconut_tail_call_of(_failure)(p, (y, x, *xs))  #301 (line in Coconut source)


            if not _coconut_match_check_2:  #302 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
                if _coconut_match_args_len == 2:  #302 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #302 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_args[0]  #302 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #302 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_45, _Choose)) and (_coconut.len(_coconut_match_temp_46) >= 1):  #302 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is _Choose and _coconut.len(_coconut_match_temp_45) == 2 else _coconut_match_data_fields(_coconut_match_temp_45, _Choose, '_Choose', 2)  #302 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_46[0]  #302 (line in Coconut source)
                            if _coconut_match_temp_47 is not None:  #302 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_match_temp_47[0]  #302 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_47[1]  #302 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_match_temp_46[1:]  #302 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_48  #302 (line in Coconut source)
                                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                                    _coconut_match_check_2 = True  #302 (line in Coconut source)
                if _coconut_match_check_2:  #302 (line in Coconut source)
                    l = _coconut_match_set_name_l  #302 (line in Coconut source)
                    r = _coconut_match_set_name_r  #302 (line in Coconut source)
                    x = _coconut_match_set_name_x  #302 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #302 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #302 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #302 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #302 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Choose(l, r), (x, *xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)

                    return _coconut_tail_call_of(_with_inputs)(  #302 (line in Coconut source)
                        (_shown(x),),  #303 (line in Coconut source)
                        _failure(  #304 (line in Coconut source)
                            l if (isinstance)(x.value, Left) else r, (x._replace(value=x.value.x), *xs)))  #305 (line in Coconut source)

            if not _coconut_match_check_2:  #308 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #308 (line in Coconut source)
                if _coconut_match_args_len == 2:  #308 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #308 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[0]  #308 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #308 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_49, _Const)) and (_coconut.len(_coconut_match_temp_50) >= 1):  #308 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is _Const and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, _Const, '_Const', 1)  #308 (line in Coconut source)
                            if _coconut_match_temp_51 is not None:  #308 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_51[0]  #308 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_match_temp_50[1:]  #308 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_52  #308 (line in Coconut source)
                                if not _coconut_match_kwargs:  #308 (line in Coconut source)
                                    _coconut_match_check_2 = True  #308 (line in Coconut source)
                if _coconut_match_check_2:  #308 (line in Coconut source)
                    p = _coconut_match_set_name_p  #308 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #308 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #308 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #308 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #308 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Const(p), (_, *xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)

                    try:  #308 (line in Coconut source)
                        _coconut_tre_check_0 = _failure is _coconut_recursive_func_0  #308 (line in Coconut source)
                    except _coconut.NameError:  #308 (line in Coconut source)
                        _coconut_tre_check_0 = False  #308 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #308 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (p, tuple(xs),), {}  #308 (line in Coconut source)
                        continue  #308 (line in Coconut source)
                    else:  #308 (line in Coconut source)
                        return _coconut_tail_call_of(_failure)(p, tuple(xs))  #308 (line in Coconut source)


            if not _coconut_match_check_2:  #309 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #309 (line in Coconut source)
                if _coconut_match_args_len == 2:  #309 (line in Coconut source)
                    if not _coconut_match_kwargs:  #309 (line in Coconut source)
                        _coconut_match_check_2 = True  #309 (line in Coconut source)
                if _coconut_match_check_2:  #309 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #309 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #309 (line in Coconut source)

                    raise TypeError("a predicate without all of its arguments")  #310 (line in Coconut source)



            if _coconut_match_check_2 is False:  #282 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _failure', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)
            return None  #282 (line in Coconut source)

    _coconut_recursive_func_0 = _failure  #282 (line in Coconut source)



if TYPE_CHECKING:  #313 (line in Coconut source)
    def _with_inputs(shown: T.Tuple[_Shown, ...], failure: _coconut.typing.Optional[_Failure]) -> _coconut.typing.Optional[_Failure]:  #313 (line in Coconut source)
        """The failure with more arguments to show, before the others."""  #313 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #313 (line in Coconut source)
            if failure is None or _coconut.isinstance(failure, _Failure):  #313 (line in Coconut source)
                pass  #313 (line in Coconut source)
            else:  #313 (line in Coconut source)
                _coconut.match_must_be_total(failure)  #313 (line in Coconut source)
        if failure is None:  #316 (line in Coconut source)
            return None  #316 (line in Coconut source)
        if _coconut.isinstance(failure, _Failure):  #317 (line in Coconut source)
            err = failure.err  #317 (line in Coconut source)
            inputs = failure.inputs  #317 (line in Coconut source)
            return _Failure(err, shown + inputs)  #317 (line in Coconut source)


        raise _coconut.NotImplementedError  #313 (line in Coconut source)
else:  #313 (line in Coconut source)
    @_coconut_match_params('2 shown, failure', {"shown": 'T.Tuple[_Shown, ...]', "failure": '_coconut.typing.Optional[_Failure]', "return": '_coconut.typing.Optional[_Failure]'})  #313 (line in Coconut source)
    def _with_inputs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
        """The failure with more arguments to show, before the others."""  #313 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        if not _coconut_match_check_3:  #316 (line in Coconut source)
            if _coconut_match_args_len == 2:  #316 (line in Coconut source)
                if _coconut_match_args[1] is None:  #316 (line in Coconut source)
                    if not _coconut_match_kwargs:  #316 (line in Coconut source)
                        _coconut_match_check_3 = True  #316 (line in Coconut source)
            if _coconut_match_check_3:  #316 (line in Coconut source)

                return None  #316 (line in Coconut source)

        if not _coconut_match_check_3:  #317 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("shown" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_match_args[0]  #317 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, _Failure):  #317 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is _Failure and _coconut.len(_coconut_match_temp_53) == 2 else _coconut_match_data_fields(_coconut_match_temp_53, _Failure, '_Failure', 2)  #317 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #317 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_54[0]  #317 (line in Coconut source)
                        _coconut_match_set_name_inputs = _coconut_match_temp_54[1]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_3 = True  #317 (line in Coconut source)
            if _coconut_match_check_3:  #317 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #317 (line in Coconut source)
                err = _coconut_match_set_name_err  #317 (line in Coconut source)
                inputs = _coconut_match_set_name_inputs  #317 (line in Coconut source)

                return _Failure(err, shown + inputs)  #317 (line in Coconut source)



        if _coconut_match_check_3 is False:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_inputs', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)




@_coconut_tco  #320 (line in Coconut source)
def eval(p: Predicate) -> Either[Err, None]:  #320 (line in Coconut source)
    """
    eval :: Predicate '[] -> Either Err ()
    -- a Left that explains the failure if it doesn't hold
    """  #324 (line in Coconut source)
    failure = _failure(p, ())  #325 (line in Coconut source)
    if failure is None:  #326 (line in Coconut source)
        return _coconut_tail_call_of(Right)(None)  #326 (line in Coconut source)
    return _coconut_tail_call_of(Left)(_pretty_failure(failure))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #320 (line in Coconut source)


def _pretty_failure(failure: _Failure) -> str:  #329 (line in Coconut source)
    _coconut_where_inputs_0 = [(prettyExpr(e), x) for e, x in failure.inputs]  #333 (line in Coconut source)
    _coconut_where_width_0 = max((len(name) for name, _ in _coconut_where_inputs_0), default=0)  #334 (line in Coconut source)


    return "".join([line + "\n" for line in [  #330 (line in Coconut source)
        failure.err, *(name.ljust(_coconut_where_width_0) + ": " + x for name, x in _coconut_where_inputs_0)]])  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_failure)  #329 (line in Coconut source)


def at(p: Predicate, name: str, rendered: str, x: T.Any) -> Predicate:  #337 (line in Coconut source)
    """
    at :: Predicate (x : xs) -> (VarName, String, x) -> Predicate xs
    -- p with its first argument, and how to show it
    """  #341 (line in Coconut source)
    return _At(p, _Input(_Var(name), rendered, x))  #342 (line in Coconut source)


# Specific predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #337 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def _infix(op: str, pred: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> Predicate:  #348 (line in Coconut source)
    """Fails by saying that op holds instead."""  #349 (line in Coconut source)
    return _coconut_tail_call_of(binary)(pred, lambda x, y: prettyExpr(_Infix(op, x, y)))  #350 (line in Coconut source)


#: eq :: Eq a => Predicate [a, a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix)  #348 (line in Coconut source)


eq = _infix("/=", (_coconut.operator.eq))  #354 (line in Coconut source)

#: ne :: Eq a => Predicate [a, a]
ne = _infix("==", (_coconut.operator.ne))  #357 (line in Coconut source)

#: lt :: Ord a => Predicate [a, a]
lt = _infix(">=", (_coconut.operator.lt))  #360 (line in Coconut source)

#: le :: Ord a => Predicate [a, a]
le = _infix(">", (_coconut.operator.le))  #363 (line in Coconut source)

#: gt :: Ord a => Predicate [a, a]
gt = _infix("<=", (_coconut.operator.gt))  #366 (line in Coconut source)

#: ge :: Ord a => Predicate [a, a]
ge = _infix("<", (_coconut.operator.ge))  #369 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def towards(target: T.Any) -> Predicate:  #372 (line in Coconut source)
    """
    towards :: (Show a, Ord a, Num a) => a -> Predicate [a, a]
    -- whether the second value isn't further from target than the first is
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(_Lam(lambda _: (on)(ge, fn(  #377 (line in Coconut source)
        "distanceToTarget", lambda x: x - target if x > target else target - x))  #378 (line in Coconut source)
        ))(target=target)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(towards)  #372 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def expect(x: T.Any) -> Predicate:  #382 (line in Coconut source)
    """
    expect :: (Show a, Eq a) => a -> Predicate '[a]
    -- whether the argument is x
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(eq)(expected=x)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expect)  #382 (line in Coconut source)


def between(lo: T.Any, hi: T.Any) -> Predicate:  #390 (line in Coconut source)
    """
    between :: (Show a, Ord a) => a -> a -> Predicate '[a]
    """  #393 (line in Coconut source)
    return le(lo=lo) + flip(le)(hi=hi)  #394 (line in Coconut source)


#: even :: Integral a => Predicate '[a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #390 (line in Coconut source)


even = satisfies("even", _even)  #398 (line in Coconut source)

#: odd :: Integral a => Predicate '[a]
odd = satisfies("odd", _odd)  #401 (line in Coconut source)

#: elem :: Eq a => Predicate [[a], a]
elem = flip(_infix("`notElem`", (_coconut_in)))  #404 (line in Coconut source)


def pairwise(p: Predicate) -> Predicate:  #407 (line in Coconut source)
    """
    pairwise :: Show a => Predicate [a, a] -> Predicate '[[a]]
    -- whether p holds for each element of a list and the next
    """  #411 (line in Coconut source)
    return _Lam(  #412 (line in Coconut source)
        lambda xs: reduce((_coconut.operator.add), [  #413 (line in Coconut source)
            (_At)((_At)(p, _element(xs, i, x)), _element(xs, i + 1, y))  #414 (line in Coconut source)
            for i, (x, y) in enumerate(windowsof(2, xs.value))]  #415 (line in Coconut source)
        , pass_))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairwise)  #407 (line in Coconut source)


def _element(xs: _Input, i: int, x: T.Any) -> _Input:  #420 (line in Coconut source)
    return _Input(_Infix("!!", xs.expr, _Var(str(i))), show(x), x)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #420 (line in Coconut source)


__all__ = [  #424 (line in Coconut source)
    "Predicate",  #425 (line in Coconut source)
    "Expr",  #426 (line in Coconut source)
    "prettyExpr",  #427 (line in Coconut source)
    "Fn",  #428 (line in Coconut source)
    "fn",  #429 (line in Coconut source)
    "fnWith",  #430 (line in Coconut source)
    "transparent",  #431 (line in Coconut source)
    "pass_",  #432 (line in Coconut source)
    "fail",  #433 (line in Coconut source)
    "unary",  #434 (line in Coconut source)
    "binary",  #435 (line in Coconut source)
    "satisfies",  #436 (line in Coconut source)
    "relatedBy",  #437 (line in Coconut source)
    "dot",  #438 (line in Coconut source)
    "split",  #439 (line in Coconut source)
    "on",  #440 (line in Coconut source)
    "flip",  #441 (line in Coconut source)
    "matchEither",  #442 (line in Coconut source)
    "matchBool",  #443 (line in Coconut source)
    "lam",  #444 (line in Coconut source)
    "Err",  #445 (line in Coconut source)
    "eval",  #446 (line in Coconut source)
    "at",  #447 (line in Coconut source)
    "eq",  #448 (line in Coconut source)
    "ne",  #449 (line in Coconut source)
    "lt",  #450 (line in Coconut source)
    "le",  #451 (line in Coconut source)
    "gt",  #452 (line in Coconut source)
    "ge",  #453 (line in Coconut source)
    "towards",  #454 (line in Coconut source)
    "expect",  #455 (line in Coconut source)
    "between",  #456 (line in Coconut source)
    "even",  #457 (line in Coconut source)
    "odd",  #458 (line in Coconut source)
    "elem",  #459 (line in Coconut source)
    "pairwise"]  #460 (line in Coconut source)
