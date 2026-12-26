#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaaf58e49

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Text/Parsec/Perm.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Parsec.Perm: parsing things that can come in any order.

    from prelude.Text.Parsec.Perm import permute, operator <$$>, operator <$?>, operator <||>, operator <|?>

    # an optional string of a's, a b, and an optional c, in any order
    test = permute(((a, b, c) => (a, b, c)) <$?> ("", many1(char("a"))) <||> char("b") <|?> ("_", char("c")))
    parse(test, "", "caab") == Right((["a", "a"], "b", "c"))

The function takes all of the results as its arguments, in the order that
the parsers were given in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #17 (line in Coconut source)
from prelude.Text.Parsec import asParsec  #17 (line in Coconut source)
from prelude.Text.Parsec import choice  #17 (line in Coconut source)
from prelude.Text.Parsec import parserReturn  #17 (line in Coconut source)


class PermParser(_coconut.NamedTuple("PermParser", [("func", '_coconut.typing.Callable[..., T.Any]'), ("items", 'T.Tuple[(_coconut.typing.Tuple[Parsec[T.Any], Maybe[T.Any]]), ...]')])):  #20 (line in Coconut source)
    """
    data PermParser tok st a
    -- a function, and the parsers (with their results if they're left out,
    --  for the ones that can be) that parse its arguments
    """  #28 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('func', 'items')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        func: _coconut.typing.Callable[..., T.Any]  #20 (line in Coconut source)
        items: T.Tuple[(_coconut.typing.Tuple[Parsec[T.Any], Maybe[T.Any]]), ...]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, items,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

    def __repr__(self) -> str:  #29 (line in Coconut source)
        return f"<PermParser of {len(self.items)} parsers>"  #29 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'items'))  #29 (line in Coconut source)

StreamPermParser = PermParser  #32 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def permute(perm: PermParser) -> Parsec[T.Any]:  #35 (line in Coconut source)
    """
    permute :: PermParser tok st a -> GenParser tok st a
    -- runs perm's parsers in whichever order their input comes in
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(_permute)(perm.func, perm.items, {})  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permute)  #35 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _permute(  #43 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #44 (line in Coconut source)
    items: T.Tuple[T.Any, ...],  #45 (line in Coconut source)
    results: T.Dict[int, T.Any]  #46 (line in Coconut source)
    ) -> Parsec[T.Any]:  #47 (line in Coconut source)
    _coconut_where_remaining_0 = [(i, item) for i, item in enumerate(items) if i not in results]  #52 (line in Coconut source)
    # (the results are finished if every parser that hasn't run has a default)
    _coconut_where_finished_0 = [  #54 (line in Coconut source)
        parserReturn(  #55 (line in Coconut source)
            func(*(  #56 (line in Coconut source)
                    results[i] if i in results else default.x  #58 (line in Coconut source)
                    for i, (_, default) in enumerate(items)))),  #59 (line in Coconut source)
        ] if all(((isinstance)(default, Just) for _, (_, default) in _coconut_where_remaining_0)) else []  #63 (line in Coconut source)


    return _coconut_tail_call_of(choice)(  #48 (line in Coconut source)
        [p.__bind__(_coconut_partial(_with_result, func, items, results, i)) for i, (p, _) in _coconut_where_remaining_0] + _coconut_where_finished_0)  #49 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_permute)  #43 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _with_result(  #66 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #67 (line in Coconut source)
    items: T.Any,  #68 (line in Coconut source)
    results: T.Dict[int, T.Any],  #69 (line in Coconut source)
    i: int,  #70 (line in Coconut source)
    x: T.Any  #71 (line in Coconut source)
    ) -> Parsec[T.Any]:  #72 (line in Coconut source)
    return _coconut_tail_call_of(_permute)(func, items, results | {i: x})  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_result)  #66 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _add(perm: PermParser, p: Parsec[T.Any], default: Maybe[T.Any]) -> PermParser:  #76 (line in Coconut source)
    return _coconut_tail_call_of(perm._replace)(items=perm.items + ((asParsec(p), default),))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #76 (line in Coconut source)


def newperm(func: _coconut.typing.Callable[..., T.Any]) -> PermParser:  #80 (line in Coconut source)
    """
    newperm :: (a -> b) -> PermParser tok st (a -> b)
    """  #83 (line in Coconut source)
    return PermParser(func, ())  #84 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(newperm)  #80 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _coconut_op_U3c_U7c_U7c_U3e(perm: PermParser, p: Parsec[T.Any]) -> PermParser:  #93 (line in Coconut source)
    """
    (<||>) :: PermParser tok st (a -> b) -> GenParser tok st a -> PermParser tok st b
    -- adds a parser that has to succeed
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_add)(perm, p, nothing)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7c_U3e)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _coconut_op_U3c_U24_U24_U3e(func: _coconut.typing.Callable[..., T.Any], p: Parsec[T.Any]) -> PermParser:  #101 (line in Coconut source)
    """
    (<$$>) :: (a -> b) -> GenParser tok st a -> PermParser tok st b
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U7c_U3e))(newperm(func), p)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U24_U24_U3e)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _coconut_op_U3c_U7c_U3f_U3e(perm: PermParser, optional: (_coconut.typing.Tuple[T.Any, Parsec[T.Any]])) -> PermParser:  #108 (line in Coconut source)
    """
    (<|?>) :: PermParser tok st (a -> b) -> (a, GenParser tok st a) -> PermParser tok st b
    -- adds a parser that can be left out, with what its result is if it is
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(_add)(perm, optional[1], Just(optional[0]))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U3f_U3e)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _coconut_op_U3c_U24_U3f_U3e(func: _coconut.typing.Callable[..., T.Any], optional: (_coconut.typing.Tuple[T.Any, Parsec[T.Any]])) -> PermParser:  #116 (line in Coconut source)
    """
    (<$?>) :: (a -> b) -> (a, GenParser tok st a) -> PermParser tok st b
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3f_U3e))(newperm(func), optional)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U24_U3f_U3e)  #116 (line in Coconut source)


__all__ = [  #123 (line in Coconut source)
    "PermParser",  #124 (line in Coconut source)
    "StreamPermParser",  #125 (line in Coconut source)
    "permute",  #126 (line in Coconut source)
    "newperm", "_coconut_op_U3c_U7c_U7c_U3e", "_coconut_op_U3c_U24_U24_U3e", "_coconut_op_U3c_U7c_U3f_U3e", "_coconut_op_U3c_U24_U3f_U3e"]  #127 (line in Coconut source)
