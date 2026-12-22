#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x67838d72

# Compiled with Coconut version 3.4.0-post_dev13
# This file was compiled from ../../../prelude-source/Data/Aeson/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Aeson.Lens: optics for JSON (the lens-aeson package).

    v = toJSON({"users": [{"name": "Ann", "age": 30}, {"name": "Bo"}]})
    v ^.. key("users") .. values .. key("name") .. _String == ["Ann", "Bo"]
    v |> key("users") .. nth(0) .. key("age") .. _Number +~ 1

They also work directly on JSON text (a str or bytes), which they parse and
write back:

    '{"a": [1, 2]}' |> key("a") .. nth(0) .~ 5 == '{"a":[5,2]}'

Unlike in Haskell, whatever is put where there was a Value is converted with
toJSON, so there's no need to write Number(5) there.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev13', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Control.Lens.At import at  #22 (line in Coconut source)
from prelude.Control.Lens.At import ix  #22 (line in Coconut source)
from prelude.Control.Lens.Indexed import itraversed  #23 (line in Coconut source)
from prelude.Control.Lens.Internal import Indexed  #24 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #24 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #25 (line in Coconut source)
from prelude.Control.Lens.Iso import mapping  #25 (line in Coconut source)
from prelude.Control.Lens.Prism import prism_  #26 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #27 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #27 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #27 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #27 (line in Coconut source)
from prelude.Data.Aeson import Value  #28 (line in Coconut source)
from prelude.Data.Aeson import Object  #28 (line in Coconut source)
from prelude.Data.Aeson import Array  #28 (line in Coconut source)
from prelude.Data.Aeson import String  #28 (line in Coconut source)
from prelude.Data.Aeson import Number  #28 (line in Coconut source)
from prelude.Data.Aeson import Bool  #28 (line in Coconut source)
from prelude.Data.Aeson import Null  #28 (line in Coconut source)
from prelude.Data.Aeson import encode  #28 (line in Coconut source)
from prelude.Data.Aeson import decode  #28 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #28 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #28 (line in Coconut source)
from prelude.Data.Aeson import Success  #28 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def _text_value(s: T.Any) -> Maybe[Value]:  #44 (line in Coconut source)
        """(AsValue) The Value of a Value or of some JSON text."""  #44 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'T.Any', "return": 'Maybe[Value]'})  #45 (line in Coconut source)
    def _text_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """(AsValue) The Value of a Value or of some JSON text."""  #44 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        if TYPE_CHECKING:  #44 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #44 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #47 (line in Coconut source)
                s = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #47 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Value):  #47 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_0  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                s = _coconut_match_set_name_s  #47 (line in Coconut source)

                return _coconut_tail_call_of(Just)(s)  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #48 (line in Coconut source)
                s = _coconut_sentinel  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #48 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, (str, bytes)):  #48 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_1  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                s = _coconut_match_set_name_s  #48 (line in Coconut source)

                return _coconut_tail_call_of(decode)(Value, s)  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)

                return nothing  #49 (line in Coconut source)



        if _coconut_match_check_0 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text_value:', _coconut_match_args)  #44 (line in Coconut source)




if TYPE_CHECKING:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def _write_back(old: T.Any, new: T.Any) -> T.Any:  #52 (line in Coconut source)
        """A new Value in the form that the old one had."""  #52 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    @_coconut_match_params('1 old, new', {"old": 'T.Any', "new": 'T.Any', "return": 'T.Any'})  #53 (line in Coconut source)
    def _write_back(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)
        """A new Value in the form that the old one had."""  #52 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #52 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

        if TYPE_CHECKING:  #52 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #52 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #52 (line in Coconut source)
        if not _coconut_match_check_1:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #55 (line in Coconut source)
                new = _coconut_sentinel  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #55 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #55 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_2  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_1 = True  #55 (line in Coconut source)
            if _coconut_match_check_1:  #55 (line in Coconut source)
                new = _coconut_match_set_name_new  #55 (line in Coconut source)

                return _coconut_tail_call_of(encode(new).decode)("utf-8")  #55 (line in Coconut source)

        if not _coconut_match_check_1:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #56 (line in Coconut source)
                new = _coconut_sentinel  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bytes):  #56 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #56 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_3  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                new = _coconut_match_set_name_new  #56 (line in Coconut source)

                return _coconut_tail_call_of(encode)(new)  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #57 (line in Coconut source)
                new = _coconut_sentinel  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #57 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_4  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                new = _coconut_match_set_name_new  #57 (line in Coconut source)

                return _coconut_tail_call_of(toJSON)(new)  #57 (line in Coconut source)



        if _coconut_match_check_1 is False:  #52 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_back:', _coconut_match_args)  #52 (line in Coconut source)




def _traverse_value(k: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #60 (line in Coconut source)
    _coconut_where_v_0 = _text_value(s)  #62 (line in Coconut source)


    return (fmap)(_coconut_partial(_write_back, s), k(_coconut_where_v_0.x)) if (isinstance)(_coconut_where_v_0, Just) else pure(s)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_traverse_value)  #60 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def _Value(k: T.Any) -> T.Any:  #65 (line in Coconut source)
        """
    _Value :: AsValue t => Prism' t Value
    -- the Value of some JSON text, if it's valid (or a Value itself); review
    --  gives a Value
    """  #65 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    @_coconut_match_params('0 k', {"k": 'T.Any', "return": 'T.Any'})  #70 (line in Coconut source)
    def _Value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)
        """
    _Value :: AsValue t => Prism' t Value
    -- the Value of some JSON text, if it's valid (or a Value itself); review
    --  gives a Value
    """  #65 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #65 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)

        if TYPE_CHECKING:  #65 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #65 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #65 (line in Coconut source)
        if not _coconut_match_check_2:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #72 (line in Coconut source)
                k = _coconut_sentinel  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #72 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_5  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_2 = True  #72 (line in Coconut source)
            if _coconut_match_check_2:  #72 (line in Coconut source)
                k = _coconut_match_set_name_k  #72 (line in Coconut source)
                if (isinstance)(k, Indexed) or callable(k) or (defines)(k, "__wander__"):  #72 (line in Coconut source)

                    return _coconut_tail_call_of(plain)(_traverse_value, k)  #72 (line in Coconut source)
                else:  #72 (line in Coconut source)
                    _coconut_match_check_2 = False  #72 (line in Coconut source)

        if not _coconut_match_check_2:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #73 (line in Coconut source)
                k = _coconut_sentinel  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #73 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_6  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_2 = True  #73 (line in Coconut source)
            if _coconut_match_check_2:  #73 (line in Coconut source)
                k = _coconut_match_set_name_k  #73 (line in Coconut source)

                return _coconut_tail_call_of(prism_(toJSON, _text_value))(k)  #73 (line in Coconut source)


#: (what a Value is replaced by can be anything with a toJSON)

        if _coconut_match_check_2 is False:  #65 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _Value:', _coconut_match_args)  #65 (line in Coconut source)




_as_json: Iso = iso(ident, toJSON)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


def _primitive(cls: T.Any, get: _coconut.typing.Callable[[T.Any], T.Any]) -> Prism:  #80 (line in Coconut source)
    return _coconut_forward_compose(prism_(cls, lambda v: Just(get(v)) if (isinstance)(v, cls) else nothing), _Value)  #81 (line in Coconut source)


#: _String :: AsValue t => Prism' t Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_primitive)  #80 (line in Coconut source)


_String: Prism = _primitive(String, ((lambda _coconut_obj: _coconut_obj.text) if TYPE_CHECKING else _coconut.operator.attrgetter("text")))  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)

#: _Bool :: AsValue t => Prism' t Bool
_Bool: Prism = _primitive(Bool, ((lambda _coconut_obj: _coconut_obj.b) if TYPE_CHECKING else _coconut.operator.attrgetter("b")))  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)

#: _Object :: AsValue t => Prism' t (KeyMap Value)
_Object: Prism = _primitive(Object, ((lambda _coconut_obj: _coconut_obj.items) if TYPE_CHECKING else _coconut.operator.attrgetter("items")))  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)

#: _Array :: AsValue t => Prism' t (Vector Value)
_Array: Prism = _primitive(Array, ((lambda _coconut_obj: _coconut_obj.elems) if TYPE_CHECKING else _coconut.operator.attrgetter("elems")))  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)

#: _Null :: AsValue t => Prism' t ()
_Null: Prism = _coconut_forward_compose(prism_(lambda _: Null(), lambda v: Just(()) if (isinstance)(v, Null) else nothing), _Value)  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)

#: nonNull :: Prism' Value Value
nonNull: Prism = prism_(ident, lambda v: nothing if (isinstance)(v, Null) else Just(v))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)

#: _Number :: AsNumber t => Prism' t Scientific
_Number: Prism = _primitive(Number, ((lambda _coconut_obj: _coconut_obj.n) if TYPE_CHECKING else _coconut.operator.attrgetter("n")))  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)

#: _Double :: AsNumber t => Prism' t Double
_Double: Prism = _coconut_forward_compose(iso(float, ident), _Number)  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)

#: _Integer :: AsNumber t => Prism' t Integer
#: -- rounded down
_Integer: Prism = _coconut_forward_compose(iso(lambda n: int(n // 1), ident), _Number)  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)

_Integral = _Integer  #112 (line in Coconut source)

#: _Key :: IsKey t => Iso' t Key
#: -- keys are strs; this decodes bytes
_Key: Iso = iso(lambda k: k.decode("utf-8", "replace") if (isinstance)(k, bytes) else k, ident)  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)

#: values :: AsValue t => IndexedTraversal' Int t Value
#: -- the elements of an array
values: IndexedTraversal = _coconut_forward_compose(_as_json, itraversed, _Array)  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: members :: AsValue t => IndexedTraversal' Key t Value
#: -- the values of an object
members: IndexedTraversal = _coconut_forward_compose(_as_json, itraversed, _Object)  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)


def key(k: str) -> Traversal:  #127 (line in Coconut source)
    """
    key :: AsValue t => Key -> Traversal' t Value
    -- the value at a key, if this is an object that has it
    """  #131 (line in Coconut source)
    return _coconut_forward_compose(_as_json, ix(k), _Object)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(key)  #127 (line in Coconut source)


def atKey(k: str) -> Traversal:  #135 (line in Coconut source)
    """
    atKey :: AsValue t => Key -> Traversal' t (Maybe Value)
    -- the value at a key, or Nothing; this can add and remove keys
    """  #139 (line in Coconut source)
    return _coconut_forward_compose(mapping(_as_json), at(k), _Object)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atKey)  #135 (line in Coconut source)


def nth(i: int) -> Traversal:  #143 (line in Coconut source)
    """
    nth :: AsValue t => Int -> Traversal' t Value
    -- an element of an array
    """  #147 (line in Coconut source)
    return _coconut_forward_compose(_as_json, ix(i), _Array)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nth)  #143 (line in Coconut source)


def _JSON(tp: T.Any) -> Prism:  #151 (line in Coconut source)
    """
    _JSON :: (FromJSON a, ToJSON a) => Prism' t a
    -- JSON as a value of a type, which Haskell infers
    """  #155 (line in Coconut source)
    return _coconut_forward_compose(prism_(toJSON, lambda v: ((lambda r: Just(r.x) if (isinstance)(r, Success) else nothing))(fromJSON(tp, v))), _Value)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_JSON)  #151 (line in Coconut source)


__all__ = ["_Value", "_String", "_Bool", "_Object", "_Array", "_Null", "nonNull", "_Number", "_Double", "_Integer", "_Integral", "_Key", "values", "members", "key", "atKey", "nth", "_JSON"]  #159 (line in Coconut source)
