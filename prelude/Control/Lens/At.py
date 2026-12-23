#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd248c410

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Control/Lens/At.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.At: optics onto what's at a key or an index.

    {"a": 1} ^. at("b") == nothing
    {"a": 1} |> at("b") ?~ 2 == {"a": 1, "b": 2}
    [1, 2, 3] |> ix(1) .~ 20 == [1, 20, 3]
    {"a", "b"} |> contains("a") .~ False == {"b"}
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #11 (line in Coconut source)
from collections.abc import Set as _Set  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.classes import rebuild  #13 (line in Coconut source)
from prelude.base.classes import _is_function  #13 (line in Coconut source)
from prelude.base.foldable import toList  #14 (line in Coconut source)
from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.instances import instance  #15 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #17 (line in Coconut source)
from prelude.Control.Lens.Internal import withIndices  #17 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #18 (line in Coconut source)
from prelude.Control.Lens.Lens import ilens  #18 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #19 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #20 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #20 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedLens  #20 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #20 (line in Coconut source)
from prelude.Data.Array import Array  #21 (line in Coconut source)
from prelude.Data.Array import update  #21 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #22 (line in Coconut source)
import prelude.Data.List.NonEmpty as NE  #23 (line in Coconut source)
from prelude.Data.Tree import Node  #24 (line in Coconut source)


class Ixed(T.Protocol):  #27 (line in Coconut source)
    """
    class Ixed m where
        ix :: Index m -> Traversal' m (IxValue m)
    -- __ix__(key, k) is ix(key)(k)(self)
    """  #32 (line in Coconut source)
    def __ix__(self, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #33 (line in Coconut source)
        ...  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _set_index(s: T.Any, i: int, b: T.Any) -> T.Any:  #36 (line in Coconut source)
        """s with b at index i."""  #36 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('0 s, i, b', {"s": 'T.Any', "i": 'int', "b": 'T.Any', "return": 'T.Any'})  #37 (line in Coconut source)
    def _set_index(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)
        """s with b at index i."""  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        if TYPE_CHECKING:  #36 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #36 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #39 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #39 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #39 (line in Coconut source)
                s = _coconut_sentinel  #39 (line in Coconut source)
                i = _coconut_sentinel  #39 (line in Coconut source)
                b = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #39 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #39 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #39 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_1  #39 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_2  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                s = _coconut_match_set_name_s  #39 (line in Coconut source)
                i = _coconut_match_set_name_i  #39 (line in Coconut source)
                b = _coconut_match_set_name_b  #39 (line in Coconut source)
                if (hasattr)(s, "_replace") and not (defines)(s, "__traverse__"):  #39 (line in Coconut source)

                    return _coconut_tail_call_of(s._replace)(**{s._fields[i]: b})  #39 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #40 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #40 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #40 (line in Coconut source)
                s = _coconut_sentinel  #40 (line in Coconut source)
                i = _coconut_sentinel  #40 (line in Coconut source)
                b = _coconut_sentinel  #40 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #40 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #40 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #40 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #40 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_4  #40 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_5  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                s = _coconut_match_set_name_s  #40 (line in Coconut source)
                i = _coconut_match_set_name_i  #40 (line in Coconut source)
                b = _coconut_match_set_name_b  #40 (line in Coconut source)

                _coconut_where_xs_0 = list(toList(s))  #41 (line in Coconut source)
                _coconut_where_n_0 = i % len(_coconut_where_xs_0)  #42 (line in Coconut source)


                return _coconut_tail_call_of(rebuild)(s, [*_coconut_where_xs_0[:_coconut_where_n_0], b, *_coconut_where_xs_0[_coconut_where_n_0 + 1:]])  #40 (line in Coconut source)


        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_index:', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def _ix_at(key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #45 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('0 key, k, s', {"key": 'T.Any', "k": '_coconut.typing.Callable[[T.Any], T.Any]', "s": 'T.Any', "return": 'T.Any'})  #46 (line in Coconut source)
    def _ix_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #45 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
        if not _coconut_match_check_1:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #47 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #47 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #47 (line in Coconut source)
                key = _coconut_sentinel  #47 (line in Coconut source)
                k = _coconut_sentinel  #47 (line in Coconut source)
                s = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #47 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #47 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #47 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_6  #47 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_7  #47 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_1 = True  #47 (line in Coconut source)
            if _coconut_match_check_1:  #47 (line in Coconut source)
                key = _coconut_match_set_name_key  #47 (line in Coconut source)
                k = _coconut_match_set_name_k  #47 (line in Coconut source)
                s = _coconut_match_set_name_s  #47 (line in Coconut source)
                if (defines)(s, "__ix__"):  #47 (line in Coconut source)

                    return _coconut_tail_call_of(method(s, "__ix__"))(key, k)  #47 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    _coconut_match_check_1 = False  #47 (line in Coconut source)

        if not _coconut_match_check_1:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #48 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #48 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #48 (line in Coconut source)
                key = _coconut_sentinel  #48 (line in Coconut source)
                k = _coconut_sentinel  #48 (line in Coconut source)
                s = _coconut_sentinel  #48 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #48 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #48 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #48 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_9  #48 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_10  #48 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, _Mapping):  #48 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_11  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_1 = True  #48 (line in Coconut source)
            if _coconut_match_check_1:  #48 (line in Coconut source)
                key = _coconut_match_set_name_key  #48 (line in Coconut source)
                k = _coconut_match_set_name_k  #48 (line in Coconut source)
                s = _coconut_match_set_name_s  #48 (line in Coconut source)

                if key in s:  #48 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(_coconut_partial(_with_key, s, key), k(s[key]))  #48 (line in Coconut source)
                return _coconut_tail_call_of(pure)(s)  #48 (line in Coconut source)

        if not _coconut_match_check_1:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #49 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #49 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #49 (line in Coconut source)
                key = _coconut_sentinel  #49 (line in Coconut source)
                k = _coconut_sentinel  #49 (line in Coconut source)
                s = _coconut_sentinel  #49 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #49 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #49 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #49 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_12  #49 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_13  #49 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, _Set):  #49 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_14  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_1 = True  #49 (line in Coconut source)
            if _coconut_match_check_1:  #49 (line in Coconut source)
                key = _coconut_match_set_name_key  #49 (line in Coconut source)
                k = _coconut_match_set_name_k  #49 (line in Coconut source)
                s = _coconut_match_set_name_s  #49 (line in Coconut source)

                if key in s:  #49 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(const(s), k(()))  #49 (line in Coconut source)
                return _coconut_tail_call_of(pure)(s)  #49 (line in Coconut source)

        if not _coconut_match_check_1:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #50 (line in Coconut source)
                key = _coconut_sentinel  #50 (line in Coconut source)
                k = _coconut_sentinel  #50 (line in Coconut source)
                s = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #50 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #50 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #50 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_15  #50 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_16  #50 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_17):  #50 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_17  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_1 = True  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)
                key = _coconut_match_set_name_key  #50 (line in Coconut source)
                k = _coconut_match_set_name_k  #50 (line in Coconut source)
                s = _coconut_match_set_name_s  #50 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda new: lambda x: new if x == key else s(x), k(s(key)))  #50 (line in Coconut source)

        if not _coconut_match_check_1:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #51 (line in Coconut source)
                key = _coconut_sentinel  #51 (line in Coconut source)
                k = _coconut_sentinel  #51 (line in Coconut source)
                s = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #51 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #51 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #51 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_18  #51 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_19  #51 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_20  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                key = _coconut_match_set_name_key  #51 (line in Coconut source)
                k = _coconut_match_set_name_k  #51 (line in Coconut source)
                s = _coconut_match_set_name_s  #51 (line in Coconut source)

                if -len(s) <= key < len(s):  #51 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(_coconut_partial(_set_index, s, key), k(s[key]))  #51 (line in Coconut source)
                return _coconut_tail_call_of(pure)(s)  #51 (line in Coconut source)



        if _coconut_match_check_1 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ix_at:', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




@_coconut_tco  #54 (line in Coconut source)
def _with_key(s: T.Any, key: T.Any, x: T.Any) -> T.Any:  #54 (line in Coconut source)
    return _coconut_tail_call_of(type(s))({**s, key: x})  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #54 (line in Coconut source)


def ix(key: T.Any) -> Traversal:  #57 (line in Coconut source)
    """
    ix :: Ixed m => Index m -> Traversal' m (IxValue m)
    -- a traversal onto the element at key (an index of a sequence, a key of
    --  a mapping, a path in a Tree, or an argument of a function), if
    --  there is one
    """  #63 (line in Coconut source)
    return _coconut_partial(plain, _coconut_partial(_ix_at, key))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ix)  #57 (line in Coconut source)


def iix(key: T.Any) -> IndexedTraversal:  #67 (line in Coconut source)
    """
    iix :: Ixed m => Index m -> IndexedTraversal' (Index m) m (IxValue m)
    """  #70 (line in Coconut source)
    return _coconut_lambda_partial(withIndices, lambda k, s: _ix_at(key, _coconut_partial(k, key), s))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iix)  #67 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _set_at(key: T.Any, s: T.Any, m: Maybe[T.Any]) -> T.Any:  #74 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('3 key, s, m', {"key": 'T.Any', "s": 'T.Any', "m": 'Maybe[T.Any]', "return": 'T.Any'})  #75 (line in Coconut source)
    def _set_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #74 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not _coconut_match_check_2:  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
                key = _coconut_sentinel  #76 (line in Coconut source)
                s = _coconut_sentinel  #76 (line in Coconut source)
                x = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #76 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[1], _Mapping)) and (_coconut.isinstance(_coconut_match_temp_21, Just)):  #76 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[1]  #76 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_2 = True  #76 (line in Coconut source)
            if _coconut_match_check_2:  #76 (line in Coconut source)
                key = _coconut_match_set_name_key  #76 (line in Coconut source)
                s = _coconut_match_set_name_s  #76 (line in Coconut source)
                x = _coconut_match_set_name_x  #76 (line in Coconut source)

                return _coconut_tail_call_of(_with_key)(s, key, x)  #76 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #77 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #77 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  # type: ignore  #77 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  # type: ignore  #77 (line in Coconut source)
                key = _coconut_sentinel  # type: ignore  #77 (line in Coconut source)
                s = _coconut_sentinel  # type: ignore  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  # type: ignore  #77 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  # type: ignore  #77 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], _Mapping):  # type: ignore  #77 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[1]  # type: ignore  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #77 (line in Coconut source)
                        _coconut_match_check_2 = True  # type: ignore  #77 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #77 (line in Coconut source)
                key = _coconut_match_set_name_key  # type: ignore  #77 (line in Coconut source)
                s = _coconut_match_set_name_s  # type: ignore  #77 (line in Coconut source)

                return _coconut_tail_call_of(type(s))({k: v for k, v in s.items() if k != key})  # type: ignore  #77 (line in Coconut source)

        if not _coconut_match_check_2:  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #78 (line in Coconut source)
                key = _coconut_sentinel  #78 (line in Coconut source)
                s = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #78 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #78 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just):  #78 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_2 = True  #78 (line in Coconut source)
            if _coconut_match_check_2:  #78 (line in Coconut source)
                key = _coconut_match_set_name_key  #78 (line in Coconut source)
                s = _coconut_match_set_name_s  #78 (line in Coconut source)

                return s | {key}  #78 (line in Coconut source)

        if not _coconut_match_check_2:  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #79 (line in Coconut source)
                key = _coconut_sentinel  #79 (line in Coconut source)
                s = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_2 = True  #79 (line in Coconut source)
            if _coconut_match_check_2:  #79 (line in Coconut source)
                key = _coconut_match_set_name_key  #79 (line in Coconut source)
                s = _coconut_match_set_name_s  #79 (line in Coconut source)

                return s - {key}  #79 (line in Coconut source)



        if _coconut_match_check_2 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_at:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




@_coconut_tco  #82 (line in Coconut source)
def _get_at(key: T.Any, s: T.Any) -> Maybe[T.Any]:  #82 (line in Coconut source)
    if key not in s:  #83 (line in Coconut source)
        return nothing  #83 (line in Coconut source)
    return _coconut_tail_call_of(Just)(s[key] if (isinstance)(s, _Mapping) else ())  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_at)  #82 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def at(key: T.Any) -> Lens:  #86 (line in Coconut source)
    """
    at :: At m => Index m -> Lens' m (Maybe (IxValue m))
    -- a lens onto the value at key in a mapping, as a Maybe (or onto
    --  whether key is in a set, as a Maybe of ()); setting it to Nothing
    --  removes the key
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(_get_at, key), _coconut_partial(_set_at, key))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #86 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def iat(key: T.Any) -> IndexedLens:  #96 (line in Coconut source)
    """
    iat :: At m => Index m -> IndexedLens' (Index m) m (Maybe (IxValue m))
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(ilens)(lambda s: (key, _get_at(key, s)), _coconut_partial(_set_at, key))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iat)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def sans(key: T.Any, s: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    sans :: At m => Index m -> m -> m
    -- a mapping or a set without a key
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(set)(at(key), nothing, s)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sans)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def contains(key: T.Any) -> Lens:  #111 (line in Coconut source)
    """
    contains :: Contains m => Index m -> Lens' m Bool
    -- whether key is in a set
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda s: key in s, lambda s, there: _set_at(key, s, Just(()) if there else nothing))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def icontains(key: T.Any) -> IndexedLens:  #119 (line in Coconut source)
    """
    icontains :: Contains m => Index m -> IndexedLens' (Index m) m Bool
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(ilens)(lambda s: (key, key in s), lambda s, there: _set_at(key, s, Just(()) if there else nothing))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(icontains)  #119 (line in Coconut source)


@instance(Array)  #126 (line in Coconut source)
class _ArrayIxed():  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def __ix__(self: T.Any, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #128 (line in Coconut source)
        _coconut_where_m_0 = self.__atMaybe__(key)  #130 (line in Coconut source)


        if (isinstance)(_coconut_where_m_0, Just):  #129 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(lambda x: update(self, [(key, x),]), k(_coconut_where_m_0.x))  #129 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self)  #129 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #128 (line in Coconut source)

@instance(NonEmpty)  #133 (line in Coconut source)
class _NonEmptyIxed():  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def __ix__(self: T.Any, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #135 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NE.fromList, _ix_at(key, k, NE.toList(self)))  #136 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #136 (line in Coconut source)

@instance(Node)  #139 (line in Coconut source)
class _TreeIxed():  #140 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        @_coconut_tco  #141 (line in Coconut source)
        def __ix__(self: T.Any, key: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #141 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #141 (line in Coconut source)
    else:  #141 (line in Coconut source)
        @_coconut_tco  #141 (line in Coconut source)
        @_coconut_match_params('0 self, key, k', {"self": 'T.Any', "key": 'T.Any', "k": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'}, classdict=_coconut.locals())  #142 (line in Coconut source)
        def __ix__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #141 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #141 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #141 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
            if not _coconut_match_check_3:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if TYPE_CHECKING:  #143 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #143 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_sentinel  #143 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_sentinel  #143 (line in Coconut source)
                    self = _coconut_sentinel  #143 (line in Coconut source)
                    key = _coconut_sentinel  #143 (line in Coconut source)
                    k = _coconut_sentinel  #143 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #143 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #143 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #143 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_25  #143 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_26  #143 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_27  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_3 = True  #143 (line in Coconut source)
                if _coconut_match_check_3:  #143 (line in Coconut source)
                    self = _coconut_match_set_name_self  #143 (line in Coconut source)
                    key = _coconut_match_set_name_key  #143 (line in Coconut source)
                    k = _coconut_match_set_name_k  #143 (line in Coconut source)
                    if not key:  #143 (line in Coconut source)

                        return _coconut_tail_call_of((fmap))(lambda x: Node(x, self.subForest), k(self.rootLabel))  #143 (line in Coconut source)
                    else:  #143 (line in Coconut source)
                        _coconut_match_check_3 = False  #143 (line in Coconut source)

            if not _coconut_match_check_3:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
                if TYPE_CHECKING:  #144 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #144 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_sentinel  #144 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_sentinel  #144 (line in Coconut source)
                    self = _coconut_sentinel  #144 (line in Coconut source)
                    key = _coconut_sentinel  #144 (line in Coconut source)
                    k = _coconut_sentinel  #144 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("k" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #144 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #144 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("k")  #144 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_28  #144 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_29  #144 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_30  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_3 = True  #144 (line in Coconut source)
                if _coconut_match_check_3:  #144 (line in Coconut source)
                    self = _coconut_match_set_name_self  #144 (line in Coconut source)
                    key = _coconut_match_set_name_key  #144 (line in Coconut source)
                    k = _coconut_match_set_name_k  #144 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(  #144 (line in Coconut source)
                        lambda ts: Node(self.rootLabel, ts),  #145 (line in Coconut source)
                        _ix_at(key[0], lambda st: _ix_at(key[1:], k, st), self.subForest))  #144 (line in Coconut source)



            if _coconut_match_check_3 is False:  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ix__:', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #144 (line in Coconut source)

__all__ = [  #149 (line in Coconut source)
    "Ixed",  #150 (line in Coconut source)
    "ix",  #151 (line in Coconut source)
    "iix",  #152 (line in Coconut source)
    "at",  #153 (line in Coconut source)
    "iat",  #154 (line in Coconut source)
    "sans",  #155 (line in Coconut source)
    "contains",  #156 (line in Coconut source)
    "icontains"]  #157 (line in Coconut source)
