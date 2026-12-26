#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4bcd01b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Lens/Cons.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Cons: the ends of lists and other sequences.

    [1, 2, 3] ^? _head == Just(1)
    "abc" |> _tail %~ str.upper == "aBC"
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import rebuild  #10 (line in Coconut source)
from prelude.base.foldable import toList  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.Control.Lens.Fold import preview  #13 (line in Coconut source)
from prelude.Control.Lens.Prism import prism  #14 (line in Coconut source)
from prelude.Control.Lens.Review import review  #15 (line in Coconut source)
from prelude.Control.Lens.Tuple import _1  #16 (line in Coconut source)
from prelude.Control.Lens.Tuple import _2  #16 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #17 (line in Coconut source)


def _parts(s: T.Any) -> T.List[T.Any]:  #20 (line in Coconut source)
    return list(toList(s))  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #20 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def _split_first(s: T.Any) -> T.Any:  #23 (line in Coconut source)
    _coconut_where_xs_0 = _parts(s)  #25 (line in Coconut source)


    if _coconut_where_xs_0:  #24 (line in Coconut source)
        return _coconut_tail_call_of(Right)((_coconut_where_xs_0[0], rebuild(s, _coconut_where_xs_0[1:])))  #24 (line in Coconut source)
    return _coconut_tail_call_of(Left)(s)  #24 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_first)  #23 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def _split_last(s: T.Any) -> T.Any:  #28 (line in Coconut source)
    _coconut_where_xs_1 = _parts(s)  #30 (line in Coconut source)


    #: _Cons :: Cons s t a b => Prism s t (a, s) (b, t)
    #: -- the first element of a sequence and the rest of it, if it has any
    if _coconut_where_xs_1:  #29 (line in Coconut source)
        return _coconut_tail_call_of(Right)((rebuild(s, _coconut_where_xs_1[:-1]), _coconut_where_xs_1[-1]))  #29 (line in Coconut source)
    return _coconut_tail_call_of(Left)(s)  #29 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_last)  #28 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(rebuild(xs, [x, *_parts(xs)])) for [x, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #35 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
        if TYPE_CHECKING:  #35 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #35 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #35 (line in Coconut source)
            x = _coconut_sentinel  #35 (line in Coconut source)
            xs = _coconut_sentinel  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #35 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #35 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut_match_temp_0[1]  #35 (line in Coconut source)
        if _coconut_match_kwargs:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)
        x = _coconut_match_set_name_x  #35 (line in Coconut source)
        xs = _coconut_match_set_name_xs  #35 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #35 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #35 (line in Coconut source)
        return _coconut_tail_call_of(rebuild)(xs, [x, *_parts(xs)])  #35 (line in Coconut source)

_Cons: Prism = prism((((lambda _coconut_lambda_arg_0: ([(rebuild(xs, [x, *_parts(xs)])) for [x, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _split_first)  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)

#: _Snoc :: Snoc s t a b => Prism s t (s, a) (t, b)
#: -- all but the last element of a sequence, and the last one, if it has any
if TYPE_CHECKING:  #39 (line in Coconut source)
    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(rebuild(xs, [*_parts(xs), x])) for [xs, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #39 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
        if TYPE_CHECKING:  #39 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #39 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #39 (line in Coconut source)
            xs = _coconut_sentinel  #39 (line in Coconut source)
            x = _coconut_sentinel  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((xs, x))', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[0]  #39 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((xs, x))', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut_match_temp_1[0]  #39 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_1[1]  #39 (line in Coconut source)
        if _coconut_match_kwargs:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((xs, x))', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)
        xs = _coconut_match_set_name_xs  #39 (line in Coconut source)
        x = _coconut_match_set_name_x  #39 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #39 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((xs, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #39 (line in Coconut source)
        return _coconut_tail_call_of(rebuild)(xs, [*_parts(xs), x])  #39 (line in Coconut source)

_Snoc: Prism = prism((((lambda _coconut_lambda_arg_0: ([(rebuild(xs, [*_parts(xs), x])) for [xs, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), _split_last)  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)

#: _head :: Cons s s a a => Traversal' s a
_head: Traversal = _coconut_forward_compose(_1, _Cons)  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)

#: _tail :: Cons s s a a => Traversal' s s
_tail: Traversal = _coconut_forward_compose(_2, _Cons)  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)

#: _init :: Snoc s s a a => Traversal' s s
_init: Traversal = _coconut_forward_compose(_1, _Snoc)  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)

#: _last :: Snoc s s a a => Traversal' s a
_last: Traversal = _coconut_forward_compose(_2, _Snoc)  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def cons(x: T.Any, xs: T.Any) -> T.Any:  #54 (line in Coconut source)
    """
    cons :: Cons s s a a => a -> s -> s
    (<|) = cons
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(review)(_Cons, (x, xs))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def uncons(s: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #62 (line in Coconut source)
    """
    uncons :: Cons s s a a => s -> Maybe (a, s)
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(preview)(_Cons, s)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def snoc(xs: T.Any, x: T.Any) -> T.Any:  #69 (line in Coconut source)
    """
    snoc :: Snoc s s a a => s -> a -> s
    (|>) = snoc
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(review)(_Snoc, (xs, x))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def unsnoc(s: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #77 (line in Coconut source)
    """
    unsnoc :: Snoc s s a a => s -> Maybe (s, a)
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(preview)(_Snoc, s)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #77 (line in Coconut source)


__all__ = [  #84 (line in Coconut source)
    "_Cons",  #85 (line in Coconut source)
    "_Snoc",  #86 (line in Coconut source)
    "_head",  #87 (line in Coconut source)
    "_tail",  #88 (line in Coconut source)
    "_init",  #89 (line in Coconut source)
    "_last",  #90 (line in Coconut source)
    "cons",  #91 (line in Coconut source)
    "uncons",  #92 (line in Coconut source)
    "snoc",  #93 (line in Coconut source)
    "unsnoc"]  #94 (line in Coconut source)
