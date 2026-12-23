#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3d588d9d

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Control/Lens/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Lens: optics with exactly one focus.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
import dataclasses as _dataclasses  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.Data.Void import absurd  #10 (line in Coconut source)
from prelude.Control.Comonad.Store import Store  #11 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #12 (line in Coconut source)
from prelude.Control.Lens.Internal import applied  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import withIndices  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import together  #13 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #14 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #15 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedLens  #15 (line in Coconut source)
from prelude.Control.Monad.State.Class import state  #16 (line in Coconut source)


def lens(getter: _coconut.typing.Callable[[T.Any], T.Any], setter: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Lens:  #19 (line in Coconut source)
    """
    lens :: (s -> a) -> (s -> b -> t) -> Lens s t a b
    -- lens(getter, setter), where setter(s, b) returns s with its focus set to b
    """  #23 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, s: (fmap)(_coconut_partial(setter, s), k(getter(s))))  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lens)  #19 (line in Coconut source)


def ilens(getter: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], setter: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> IndexedLens:  #27 (line in Coconut source)
    """
    ilens :: (s -> (i, a)) -> (s -> b -> t) -> IndexedLens i s t a b
    """  #30 (line in Coconut source)
    return _coconut_lambda_partial(withIndices, lambda k, s: (fmap)(_coconut_partial(setter, s), k(*getter(s))))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ilens)  #27 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def withLens(l: Lens, func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any, T.Any], T.Any]], T.Any]) -> T.Any:  #34 (line in Coconut source)
    """
    withLens :: Lens s t a b -> ((s -> a) -> (s -> b -> t) -> r) -> r
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(func)(_coconut_partial(view, l), lambda s, b: set(l, b, s))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withLens)  #34 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _replaced(s: T.Any, **changes: T.Any) -> T.Any:  #41 (line in Coconut source)
    if _dataclasses.is_dataclass(s):  #42 (line in Coconut source)
        return _coconut_tail_call_of(T.cast(T.Any, _dataclasses.replace))(s, **changes)  #42 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(**changes)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #41 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def field(name: str) -> Lens:  #45 (line in Coconut source)
    """
    field :: String -> Lens' s a
    -- a lens onto an attribute of a data type, namedtuple, or dataclass
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda s: getattr(s, name), lambda s, b: _replaced(s, **{name: b}))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _choose(funcs: _coconut.typing.Sequence[T.Any], e: Either) -> T.Any:  #53 (line in Coconut source)
    return _coconut_tail_call_of(either)(_coconut_base_compose(funcs[0], (_coconut_partial(fmap, Left), 0, False)), _coconut_base_compose(funcs[1], (_coconut_partial(fmap, Right), 0, False)), e)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #53 (line in Coconut source)


def choosing(l: Lens, r: Lens) -> Lens:  #57 (line in Coconut source)
    """
    choosing :: Lens s t a b -> Lens s' t' a b -> Lens (Either s s') (Either t t') a b
    -- works on either side of an Either, or for any traversals
    """  #61 (line in Coconut source)
    return lambda k: together(_choose, l(k), r(k))  #62 (line in Coconut source)


#: chosen :: IndexPreservingLens (Either a a) (Either b b) a b
#: -- what's in an Either, whichever side it's on
if not TYPE_CHECKING: _coconut_lazy_annotate_def(choosing)  #57 (line in Coconut source)


chosen: Lens = choosing(ident, ident)  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def alongside(l: Lens, r: Lens) -> Lens:  #70 (line in Coconut source)
    """
    alongside :: Lens s t a b -> Lens s' t' a' b' -> Lens (s, s') (t, t') (a, a') (b, b')
    """  #73 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((view(l, x), view(r, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #75 (line in Coconut source)
    else:  #74 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #74 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
            _coconut_match_check_0 = False  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #74 (line in Coconut source)
                x = _coconut_sentinel  #74 (line in Coconut source)
                y = _coconut_sentinel  #74 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #74 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #74 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #74 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_0[1]  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                x = _coconut_match_set_name_x  #74 (line in Coconut source)
                y = _coconut_match_set_name_y  #74 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #74 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y)) => (view(l, x), view(r, y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
            if _coconut_match_check_0 is False:  #74 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((x, y)) => (view(l, x), view(r, y))),', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
            return (view(l, x), view(r, y))  #75 (line in Coconut source)

    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((set(l, new_x, x), set(r, new_y, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [new_x, new_y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #76 (line in Coconut source)
    else:  #74 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #74 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
            _coconut_match_check_1 = False  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_new_x = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_new_y = _coconut_sentinel  #74 (line in Coconut source)
                x = _coconut_sentinel  #74 (line in Coconut source)
                y = _coconut_sentinel  #74 (line in Coconut source)
                new_x = _coconut_sentinel  #74 (line in Coconut source)
                new_y = _coconut_sentinel  #74 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
            if _coconut_match_args_len == 2:  #74 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #74 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2) and ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #74 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #74 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[1]  #74 (line in Coconut source)
                    _coconut_match_set_name_new_x = _coconut_match_temp_2[0]  #74 (line in Coconut source)
                    _coconut_match_set_name_new_y = _coconut_match_temp_2[1]  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_1 = True  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)
                x = _coconut_match_set_name_x  #74 (line in Coconut source)
                y = _coconut_match_set_name_y  #74 (line in Coconut source)
                new_x = _coconut_match_set_name_new_x  #74 (line in Coconut source)
                new_y = _coconut_match_set_name_new_y  #74 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #74 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, y), (new_x, new_y)) => (\\set(l, new_x, x), \\set(r, new_y, y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
            if _coconut_match_check_1 is False:  #74 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((x, y), (new_x, new_y)) => (\\set(l, new_x, x), \\set(r, new_y, y))),', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
            return (set(l, new_x, x), set(r, new_y, y))  #76 (line in Coconut source)

    return _coconut_tail_call_of(lens)(  #74 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((view(l, x), view(r, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #75 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((set(l, new_x, x), set(r, new_y, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [new_x, new_y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alongside)  #70 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def inside(l: Lens) -> Lens:  #80 (line in Coconut source)
    """
    inside :: Lens s t a b -> Lens (e -> s) (e -> t) (e -> a) (e -> b)
    -- a lens onto what a function returns, as a lens onto a function
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda f: _coconut_base_compose(f, (_coconut_partial(view, l), 0, False)), lambda f, g: lambda e: set(l, g(e), f(e)))  #85 (line in Coconut source)


#: united :: Lens' a ()
#: -- there's a () in everything
if not TYPE_CHECKING: _coconut_lazy_annotate_def(inside)  #80 (line in Coconut source)


united: Lens = lens(const(()), lambda s, _: s)  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


def devoid(_k: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #93 (line in Coconut source)
    """
    devoid :: Over p f Void Void a b
    -- a lens onto anything inside a Void, since there isn't one
    """  #97 (line in Coconut source)
    return absurd  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(devoid)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def locus(k: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #101 (line in Coconut source)
    """
    locus :: ComonadStore a => Lens' (w a s) a
    -- the position of a Store
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(lens(((lambda _coconut_obj: _coconut_obj.position) if TYPE_CHECKING else _coconut.operator.attrgetter("position")), lambda w, p: Store(w.accessor, p)))(k)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locus)  #101 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut.typing.overload  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def storing(l: Lens, x: T.Any, s: T.Any) -> T.Any:  #109 (line in Coconut source)
        """
    storing :: ALens s t a b -> b -> s -> t
    -- set; and storing(l, s) takes s apart into a Store of its focus and
    --  what's around it (what lens calls a Context): extract gives s back,
    --  and peek(b, ...) sets the focus
    """  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
    @_coconut.typing.overload  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def storing(l: Lens, s: T.Any) -> Store[T.Any, T.Any]:  #109 (line in Coconut source)
        """
    storing :: ALens s t a b -> b -> s -> t
    -- set; and storing(l, s) takes s apart into a Store of its focus and
    --  what's around it (what lens calls a Context): extract gives s back,
    --  and peek(b, ...) sets the focus
    """  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def storing(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    storing :: ALens s t a b -> b -> s -> t
    -- set; and storing(l, s) takes s apart into a Store of its focus and
    --  what's around it (what lens calls a Context): extract gives s back,
    --  and peek(b, ...) sets the focus
    """  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params(('0 l, x, s', '0 l, s'))  #115 (line in Coconut source)
    def storing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    storing :: ALens s t a b -> b -> s -> t
    -- set; and storing(l, s) takes s apart into a Store of its focus and
    --  what's around it (what lens calls a Context): extract gives s back,
    --  and peek(b, ...) sets the focus
    """  #109 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #109 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
        if not _coconut_match_check_2:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #118 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #118 (line in Coconut source)
                l = _coconut_sentinel  #118 (line in Coconut source)
                x = _coconut_sentinel  #118 (line in Coconut source)
                s = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #118 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #118 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_3  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #118 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_5  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                l = _coconut_match_set_name_l  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
                s = _coconut_match_set_name_s  #118 (line in Coconut source)

                return _coconut_tail_call_of(set)(l, x, s)  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #119 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #119 (line in Coconut source)
                l = _coconut_sentinel  #119 (line in Coconut source)
                s = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #119 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #119 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_6  #119 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_7  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                l = _coconut_match_set_name_l  #119 (line in Coconut source)
                s = _coconut_match_set_name_s  #119 (line in Coconut source)

                return _coconut_tail_call_of(applied)(l, lambda x: Store(ident, x), s)  #119 (line in Coconut source)



        if _coconut_match_check_2 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def storing:', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




def overA(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #122 (line in Coconut source)
    """
    overA :: Arrow ar => LensLike (Context a b) s t a b -> ar a b -> ar s t
    """  #125 (line in Coconut source)
    return lambda s: set(l, func(view(l, s)), s)  #126 (line in Coconut source)


# Updating and also returning something (for the operators <%~, <<%~, ...):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overA)  #122 (line in Coconut source)


class _Also(_coconut.typing.NamedTuple("_Also", [("first", 'T.Any'), ("second", 'T.Any')])):  #132 (line in Coconut source)
    """The writer functor: a value and something else to return, which <*> mappends."""  #133 (line in Coconut source)

    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('first', 'second')  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        first: T.Any  #132 (line in Coconut source)
        second: T.Any  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> _Also:  #135 (line in Coconut source)
        return _Also(self.first, func(self.second))  #135 (line in Coconut source)


    @staticmethod  #137 (line in Coconut source)
    def __pure__(x: T.Any) -> _Also:  #138 (line in Coconut source)
        return _Also(mempty, x)  #138 (line in Coconut source)


    def __ap__(self, other: _Also) -> _Also:  #140 (line in Coconut source)
        return _Also(mappend(self.first, other.first), self.second(other.second))  #140 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #140 (line in Coconut source)

def overWith(l: Lens, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #143 (line in Coconut source)
    """
    overWith :: Lens s t a b -> (a -> (r, b)) -> s -> (r, t)
    -- updates the focus and returns something about it too, as Haskell's
    --  l %%~ func does with a pair (over a traversal, the results are mappended)
    """  #148 (line in Coconut source)
    _coconut_where_res_0 = (asTypeOf)(applied(l, lambda x: _Also(*func(x)), s), _Also(mempty, None))  #150 (line in Coconut source)


    return (_coconut_where_res_0.first, _coconut_where_res_0.second)  #149 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(overWith)  #143 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def overNew(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #153 (line in Coconut source)
    """
    overNew :: Lens s t a b -> (a -> b) -> s -> (b, t)
    -- (<%~): updates the focus and returns its new value too
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(overWith)(l, _coconut_base_compose(func, ((lambda y: (y, y)), 0, False)), s)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overNew)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def overOld(l: Lens, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #161 (line in Coconut source)
    """
    overOld :: Lens s t a b -> (a -> b) -> s -> (a, t)
    -- (<<%~): updates the focus and returns its old value too
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(overWith)(l, lambda x: (x, func(x)), s)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overOld)  #161 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def modifyingWith(l: Lens, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #169 (line in Coconut source)
    """
    modifyingWith :: MonadState s m => Lens s s a b -> (a -> (r, b)) -> m r
    -- overWith on the state: x = await modifyingWith(l, func)
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(state)(_coconut_partial(overWith, l, func))  #174 (line in Coconut source)


# In Haskell, a lens has to be cloned to be used twice after passing it to a
#  function, and fusing makes composition faster; here, they do nothing.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyingWith)  #169 (line in Coconut source)


cloneLens = ident  #179 (line in Coconut source)
cloneIndexedLens = ident  #180 (line in Coconut source)
cloneIndexPreservingLens = ident  #181 (line in Coconut source)
fusing = ident  #182 (line in Coconut source)


__all__ = [  #185 (line in Coconut source)
    "lens",  #186 (line in Coconut source)
    "ilens",  #187 (line in Coconut source)
    "withLens",  #188 (line in Coconut source)
    "field",  #189 (line in Coconut source)
    "choosing",  #190 (line in Coconut source)
    "chosen",  #191 (line in Coconut source)
    "alongside",  #192 (line in Coconut source)
    "inside",  #193 (line in Coconut source)
    "united",  #194 (line in Coconut source)
    "devoid",  #195 (line in Coconut source)
    "locus",  #196 (line in Coconut source)
    "storing",  #197 (line in Coconut source)
    "overA",  #198 (line in Coconut source)
    "overWith",  #199 (line in Coconut source)
    "overNew",  #200 (line in Coconut source)
    "overOld",  #201 (line in Coconut source)
    "modifyingWith",  #202 (line in Coconut source)
    "cloneLens",  #203 (line in Coconut source)
    "cloneIndexedLens",  #204 (line in Coconut source)
    "cloneIndexPreservingLens",  #205 (line in Coconut source)
    "fusing"]  #206 (line in Coconut source)
