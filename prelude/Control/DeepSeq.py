#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd0b0c40f

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Control/DeepSeq.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.DeepSeq (the deepseq package): full evaluation.

Python is strict, so values are already in normal form, except for lazy
iterators: Coconut's map, filter, and zip, generators, and so on. force
evaluates those, into lists, everywhere inside a value (in containers,
data types' fields, Maybe and Either, ...) and returns the evaluated
value; deepseq and ($!!) evaluate their first argument that way and pass
on the second. A type can define __rnf__(self) to evaluate itself (any
result is ignored) and __force__(self) to return its evaluated form.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
import collections.abc as _abc  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.foldable import toList  #18 (line in Coconut source)
from prelude.Data.Bifoldable import bifoldMap  #19 (line in Coconut source)


def _is_lazy(x: T.Any) -> bool:  #22 (line in Coconut source)
# an iterator, or a lazy Coconut built-in like map or reiterable, rather than a container
    return (isinstance)(x, _abc.Iterator) or ((isinstance)(x, _abc.Iterable) and not (isinstance)(x, (_abc.Sequence, _abc.Set, _abc.Mapping, bytes, bytearray)) and type(x).__module__ != "builtins")  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_lazy)  #22 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def force(x: T.Any) -> T.Any:  #31 (line in Coconut source)
        """
    force :: NFData a => a -> a
    -- x with every lazy iterator inside it evaluated into a list
    """  #31 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #35 (line in Coconut source)
    def force(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)
        """
    force :: NFData a => a -> a
    -- x with every lazy iterator inside it evaluated into a list
    """  #31 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #31 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #31 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #31 (line in Coconut source)
        if TYPE_CHECKING:  #31 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #31 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #31 (line in Coconut source)
        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                x = _coconut_sentinel  #37 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #37 (line in Coconut source)
                    x = _coconut_match_set_name_x  #37 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__force__")):  #37 (line in Coconut source)
                _coconut_match_check_0 = False  #37 (line in Coconut source)

            if _coconut_match_check_0:  #37 (line in Coconut source)

                    if TYPE_CHECKING:  #37 (line in Coconut source)
                        assert (defines)(x, "__force__")  #37 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__force__"))()  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                x = _coconut_sentinel  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #38 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #38 (line in Coconut source)
                    x = _coconut_match_set_name_x  #38 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__rnf__")):  #38 (line in Coconut source)
                _coconut_match_check_0 = False  #38 (line in Coconut source)

            if _coconut_match_check_0:  #38 (line in Coconut source)

                    if TYPE_CHECKING:  #38 (line in Coconut source)
                        assert (defines)(x, "__rnf__")  #38 (line in Coconut source)
                    return ident(x, side_effect=lambda _: method(x, "__rnf__")())  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                x = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #39 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, (str, bytes, int, float, complex)):  #39 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #39 (line in Coconut source)
                    x = _coconut_match_set_name_x  #39 (line in Coconut source)

            if _coconut_match_check_0:  #39 (line in Coconut source)

                    return x  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                x = _coconut_sentinel  #40 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #40 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #40 (line in Coconut source)
                    x = _coconut_match_set_name_x  #40 (line in Coconut source)
            if _coconut_match_check_0 and not ((hasattr)(x, "_fields")):  #40 (line in Coconut source)
                _coconut_match_check_0 = False  #40 (line in Coconut source)

            if _coconut_match_check_0:  #40 (line in Coconut source)

                    if TYPE_CHECKING:  #40 (line in Coconut source)
                        assert (hasattr)(x, "_fields")  #40 (line in Coconut source)
                    return _coconut_tail_call_of(type(x)._make)(map(force, x))  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                x = _coconut_sentinel  #41 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, _abc.Mapping):  #41 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #41 (line in Coconut source)
                    x = _coconut_match_set_name_x  #41 (line in Coconut source)

            if _coconut_match_check_0:  #41 (line in Coconut source)

                    return _coconut_tail_call_of(T.cast(T.Any, type(x)))({k: force(v) for k, v in x.items()})  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #42 (line in Coconut source)
            if TYPE_CHECKING:  #42 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                x = _coconut_sentinel  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #42 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, (tuple, list, frozenset, set)):  #42 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #42 (line in Coconut source)
                    x = _coconut_match_set_name_x  #42 (line in Coconut source)

            if _coconut_match_check_0:  #42 (line in Coconut source)

                    return _coconut_tail_call_of(T.cast(T.Any, type(x)))(map(force, x))  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
                x = _coconut_sentinel  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #43 (line in Coconut source)
                if (_is_lazy)(_coconut_match_temp_6):  #43 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #43 (line in Coconut source)
                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                        _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #43 (line in Coconut source)
                    x = _coconut_match_set_name_x  #43 (line in Coconut source)

            if _coconut_match_check_0:  #43 (line in Coconut source)

                    return [force(y) for y in x]  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #44 (line in Coconut source)
                x = _coconut_sentinel  #44 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #44 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #44 (line in Coconut source)
                    x = _coconut_match_set_name_x  #44 (line in Coconut source)

            if _coconut_match_check_0:  #44 (line in Coconut source)

                    return x  #44 (line in Coconut source)



        if _coconut_match_check_0 is False:  #31 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def force:', _coconut_match_args)  #31 (line in Coconut source)




@_coconut_tco  #47 (line in Coconut source)
def rnf(x: T.Any) -> None:  #47 (line in Coconut source)
    """
    rnf :: NFData a => a -> ()
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of((const(None)))(force(x))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rnf)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def deepseq(x: T.Any, y: T.Any) -> T.Any:  #54 (line in Coconut source)
    """
    deepseq :: NFData a => a -> b -> b
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of((const(y)))(force(x))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deepseq)  #54 (line in Coconut source)


def rwhnf(x: T.Any) -> None:  #61 (line in Coconut source)
    """
    rwhnf :: a -> ()
    -- (Python values are always in weak head normal form)
    """  #65 (line in Coconut source)
    return None  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rwhnf)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def rnf1(x: T.Any) -> None:  #69 (line in Coconut source)
    """
    rnf1 :: (NFData1 f, NFData a) => f a -> ()
    -- rnf, since rnf already works on every type constructor
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(rnf)(x)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rnf1)  #69 (line in Coconut source)


rnf2 = rnf1  #77 (line in Coconut source)


def liftRnf(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> None:  #80 (line in Coconut source)
    """
    liftRnf :: NFData1 f => (a -> ()) -> f a -> ()
    -- evaluates x's elements with func
    """  #84 (line in Coconut source)
    return ident(None, side_effect=lambda _: consume(map(func, toList(x))))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRnf)  #80 (line in Coconut source)


def liftRnf2(func1: _coconut.typing.Callable[[T.Any], T.Any], func2: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> None:  #88 (line in Coconut source)
    """
    liftRnf2 :: NFData2 p => (a -> ()) -> (b -> ()) -> p a b -> ()
    """  #91 (line in Coconut source)
    return ident(None, side_effect=lambda _: bifoldMap((lambda y: [func1(y),]), (lambda y: [func2(y),]), x))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRnf2)  #88 (line in Coconut source)


class Unit(_coconut.collections.namedtuple("Unit", ())):  #95 (line in Coconut source)
    """
    newtype Unit = Unit {runUnit :: ()}
    -- a Monoid whose (<>) is seq, for evaluating things with foldMap
    """  #99 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ()  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

    def __mappend__(self, other: Unit) -> Unit:  #100 (line in Coconut source)
        return other  #100 (line in Coconut source)


    @staticmethod  #102 (line in Coconut source)
    def __mempty__() -> Unit:  #103 (line in Coconut source)
        return Unit()  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

def runUnit(unit: Unit) -> T.Tuple[()]:  #106 (line in Coconut source)
    """
    runUnit :: Unit -> ()
    """  #109 (line in Coconut source)
    return ()  #110 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(runUnit)  #106 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _coconut_op_U24_U21_U21(func, x):  #116 (line in Coconut source)
    """
    ($!!) :: NFData a => (a -> b) -> a -> b
    -- func applied to force(x)
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(func)(force(x))  #121 (line in Coconut source)





@_coconut_tco  #127 (line in Coconut source)
def _coconut_op_U3c_U24_U21_U21_U3e(func, m):  #127 (line in Coconut source)
    """
    (<$!!>) :: (Monad m, NFData b) => (a -> b) -> m a -> m b
    -- fmap, forcing the result
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_base_compose(func, (force, 0, False)), m)  #132 (line in Coconut source)



__all__ = ["force", "rnf", "deepseq", "rwhnf", "_coconut_op_U24_U21_U21", "_coconut_op_U3c_U24_U21_U21_U3e", "rnf1", "rnf2", "liftRnf", "liftRnf2", "Unit", "runUnit"]  #135 (line in Coconut source)
