#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c0049d2

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Express/Fold.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express.Fold: several expressions in one, whatever their types.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import error  #7 (line in Coconut source)
from prelude.Data.Express.Core import App  #8 (line in Coconut source)
from prelude.Data.Express.Core import Expr  #8 (line in Coconut source)
from prelude.Data.Express.Core import showExpr  #8 (line in Coconut source)
from prelude.Data.Express.Core import unfoldApp  #8 (line in Coconut source)
from prelude.Data.Express.Core import Value  #8 (line in Coconut source)
from prelude.Data.Express.Utils import mkFunTy  #9 (line in Coconut source)
from prelude.Data.Express.Utils import TypeRep  #9 (line in Coconut source)
from prelude.Data.Express.Utils import typeRep  #9 (line in Coconut source)


class Folded(_coconut.collections.namedtuple("Folded", ())):  #12 (line in Coconut source)
    """What fold, foldPair, and foldTrio make, which isn't for evaluating."""  #13 (line in Coconut source)


    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ()  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

_FOLDED: TypeRep = typeRep(Folded)  #16 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)
_ANY: TypeRep = typeRep(T.Any)  #17 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #17 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def _folding(name: str, arity: int) -> Expr:  #20 (line in Coconut source)
    return _coconut_tail_call_of(Value)(name, reduce(lambda t, _n: (mkFunTy)(_ANY, t), range(arity), _FOLDED), Folded())  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folding)  #20 (line in Coconut source)


_PAIR: Expr = _folding(",", 2)  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)
_TRIO: Expr = _folding(",,", 3)  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)
_NIL: Expr = _folding("[]", 0)  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)
_CONS: Expr = _folding(":", 2)  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)


def foldApp(es: _coconut.typing.Iterable[Expr]) -> Expr:  #30 (line in Coconut source)
    """
    foldApp :: [Expr] -> Expr
    -- applies the first to the rest
    """  #34 (line in Coconut source)
    return reduce(App, es)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldApp)  #30 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def foldPair(pair: (_coconut.typing.Tuple[Expr, Expr])) -> Expr:  #38 (line in Coconut source)
    """
    foldPair :: (Expr,Expr) -> Expr
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(_PAIR)(*pair)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldPair)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def unfoldPair(e: Expr) -> (_coconut.typing.Tuple[Expr, Expr]):  #45 (line in Coconut source)
    """
    unfoldPair :: Expr -> (Expr,Expr)
    """  #48 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #49 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        if TYPE_CHECKING:  #49 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #49 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #49 (line in Coconut source)
            x = _coconut.unmatched  #49 (line in Coconut source)
            y = _coconut.unmatched  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, x, y))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #49 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, x, y))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_0[1]  #49 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_0[2]  #49 (line in Coconut source)
        if _coconut_match_kwargs:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, x, y))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
        x = _coconut_match_set_name_x  #49 (line in Coconut source)
        y = _coconut_match_set_name_y  #49 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #49 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)
        return (x, y)  #49 (line in Coconut source)

    return _coconut_tail_call_of(((_coconut_lambda_0)))(_unfolded(",", e))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldPair)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def foldTrio(trio: (_coconut.typing.Tuple[Expr, Expr, Expr])) -> Expr:  #52 (line in Coconut source)
    """
    foldTrio :: (Expr,Expr,Expr) -> Expr
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(_TRIO)(*trio)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldTrio)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def unfoldTrio(e: Expr) -> (_coconut.typing.Tuple[Expr, Expr, Expr]):  #59 (line in Coconut source)
    """
    unfoldTrio :: Expr -> (Expr,Expr,Expr)
    """  #62 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #63 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #63 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #63 (line in Coconut source)
            _coconut_match_set_name_z = _coconut.unmatched  #63 (line in Coconut source)
            x = _coconut.unmatched  #63 (line in Coconut source)
            y = _coconut.unmatched  #63 (line in Coconut source)
            z = _coconut.unmatched  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, x, y, z))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[0]  #63 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 4)):  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, x, y, z))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_1[1]  #63 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_1[2]  #63 (line in Coconut source)
        _coconut_match_set_name_z = _coconut_match_temp_1[3]  #63 (line in Coconut source)
        if _coconut_match_kwargs:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, x, y, z))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
        x = _coconut_match_set_name_x  #63 (line in Coconut source)
        y = _coconut_match_set_name_y  #63 (line in Coconut source)
        z = _coconut_match_set_name_z  #63 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #63 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, x, y, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)
        return (x, y, z)  #63 (line in Coconut source)

    return _coconut_tail_call_of(((_coconut_lambda_1)))(_unfolded(",,", e))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTrio)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _unfolded(name: str, e: Expr) -> _coconut.typing.Sequence[Expr]:  #66 (line in Coconut source)
    if e.head.name == name and e.nargs == len(name) + 1:  #67 (line in Coconut source)
        return _coconut_tail_call_of(unfoldApp)(e)  #67 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Data.Express: not several expressions in one: {showExpr(e)}")  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unfolded)  #66 (line in Coconut source)


def fold(es: _coconut.typing.Sequence[Expr]) -> Expr:  #72 (line in Coconut source)
    """
    fold :: [Expr] -> Expr
    """  #75 (line in Coconut source)
    return reduce(lambda rest, e: _CONS(e, rest), reversed(es), _NIL)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #72 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def unfold(e: Expr) -> _coconut.typing.Sequence[Expr]:  #79 (line in Coconut source)
        """
    unfold :: Expr -> [Expr]
    -- the expressions that fold joined, or that are joined in a list
    """  #79 (line in Coconut source)

        if _coconut.isinstance(e, App) and _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #85 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, App)  #85 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_0))[0]  #85 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Value)  #85 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Value)(_coconut_case_item_1))[0]  #85 (line in Coconut source)
            assert _coconut_case_item_2 == ":"  #85 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_0))[1]  #85 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #85 (line in Coconut source)
            return [x, *unfold(rest)]  #85 (line in Coconut source)
        if _coconut.isinstance(e, Value):  #86 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Value)(e))[0]  #86 (line in Coconut source)
            if name in ("[]", '""'):  #86 (line in Coconut source)
                return []  #86 (line in Coconut source)
        return error(  #87 (line in Coconut source)
            f"Data.Express.unfold: cannot unfold expression: {showExpr(e)}")  #88 (line in Coconut source)


else:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": '_coconut.typing.Sequence[Expr]'})  #79 (line in Coconut source)
    def unfold(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """
    unfold :: Expr -> [Expr]
    -- the expressions that fold joined, or that are joined in a list
    """  #79 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #85 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, App, 'App', 2, data=False)  #85 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #85 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #85 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_3[1]  #85 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #85 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, App, 'App', 2, data=False)  #85 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #85 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_temp_5[0]  #85 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_5[1]  #85 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_6, Value if TYPE_CHECKING or _coconut_type(Value) is _coconut_type else _coconut_checkable(Value)):  #85 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Value, 'Value', 1, data=False)  #85 (line in Coconut source)
                                    if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] == ":"):  #85 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #85 (line in Coconut source)

                return [x, *unfold(rest)]  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Value if TYPE_CHECKING or _coconut_type(Value) is _coconut_type else _coconut_checkable(Value)):  #86 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Value, 'Value', 1, data=False)  #86 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_9[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                name = _coconut_match_set_name_name  #86 (line in Coconut source)
                if name in ("[]", '""'):  #86 (line in Coconut source)

                    return []  #86 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    _coconut_match_check_0 = False  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #87 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_10  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                e = _coconut_match_set_name_e  #87 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #87 (line in Coconut source)
                    f"Data.Express.unfold: cannot unfold expression: {showExpr(e)}")  #88 (line in Coconut source)



        if _coconut_match_check_0 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\unfold', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




__all__ = [  #92 (line in Coconut source)
    "fold",  #93 (line in Coconut source)
    "foldApp",  #94 (line in Coconut source)
    "Folded",  #95 (line in Coconut source)
    "foldPair",  #96 (line in Coconut source)
    "foldTrio",  #97 (line in Coconut source)
    "unfold",  #98 (line in Coconut source)
    "unfoldPair",  #99 (line in Coconut source)
    "unfoldTrio"]  #100 (line in Coconut source)
