#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a196da0

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Control/Comonad/Trans/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Comonad.Trans.Class: getting at the comonad inside a comonad
transformer (EnvT, StoreT, or TracedT).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.instances import noInstance  #8 (line in Coconut source)


if TYPE_CHECKING:  #11 (line in Coconut source)
    @_coconut_tco  #11 (line in Coconut source)
    def lower(w: T.Any) -> T.Any:  #11 (line in Coconut source)
        """
    lower :: (ComonadTrans t, Comonad w) => t w a -> w a
    -- the comonad inside (the dual of lift), from its __lower__() method
    """  #11 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    @_coconut_tco  #11 (line in Coconut source)
    @_coconut_match_params('0 w', {"w": 'T.Any', "return": 'T.Any'})  #15 (line in Coconut source)
    def lower(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #11 (line in Coconut source)
        """
    lower :: (ComonadTrans t, Comonad w) => t w a -> w a
    -- the comonad inside (the dual of lift), from its __lower__() method
    """  #11 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #11 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #11 (line in Coconut source)

        if TYPE_CHECKING:  #11 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #11 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #11 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #11 (line in Coconut source)
        if not _coconut_match_check_0:  #17 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #17 (line in Coconut source)
            if TYPE_CHECKING:  #17 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #17 (line in Coconut source)
                w = _coconut_sentinel  #17 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #17 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #17 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_0  #17 (line in Coconut source)
                if not _coconut_match_kwargs:  #17 (line in Coconut source)
                    _coconut_match_check_0 = True  #17 (line in Coconut source)
            if _coconut_match_check_0:  #17 (line in Coconut source)
                w = _coconut_match_set_name_w  #17 (line in Coconut source)
                if (defines)(w, "__lower__"):  #17 (line in Coconut source)

                    return _coconut_tail_call_of(method(w, "__lower__"))()  #17 (line in Coconut source)
                else:  #17 (line in Coconut source)
                    _coconut_match_check_0 = False  #17 (line in Coconut source)

        if not _coconut_match_check_0:  #18 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #18 (line in Coconut source)
            if TYPE_CHECKING:  #18 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #18 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #18 (line in Coconut source)
                w = _coconut_sentinel  #18 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("w" in _coconut_match_kwargs)):  #18 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("w")  #18 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1  #18 (line in Coconut source)
                if not _coconut_match_kwargs:  #18 (line in Coconut source)
                    _coconut_match_check_0 = True  #18 (line in Coconut source)
            if _coconut_match_check_0:  #18 (line in Coconut source)
                w = _coconut_match_set_name_w  #18 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ComonadTrans", w)  #18 (line in Coconut source)



        if _coconut_match_check_0 is False:  #11 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lower:', _coconut_match_args, _coconut_match_kwargs)  #11 (line in Coconut source)




if TYPE_CHECKING:  #21 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def cohoist(nat: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> T.Any:  #21 (line in Coconut source)
        """
    cohoist :: (ComonadHoist t, Comonad w, Comonad v) => (forall x. w x -> v x) -> t w a -> t v a
    -- applies nat to the comonad inside, with its __cohoist__(nat) method
    """  #21 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    @_coconut_match_params('0 nat, w', {"nat": '_coconut.typing.Callable[[T.Any], T.Any]', "w": 'T.Any', "return": 'T.Any'})  #25 (line in Coconut source)
    def cohoist(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #21 (line in Coconut source)
        """
    cohoist :: (ComonadHoist t, Comonad w, Comonad v) => (forall x. w x -> v x) -> t w a -> t v a
    -- applies nat to the comonad inside, with its __cohoist__(nat) method
    """  #21 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #21 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #21 (line in Coconut source)

        if TYPE_CHECKING:  #21 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #21 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #21 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #21 (line in Coconut source)
        if not _coconut_match_check_1:  #27 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #27 (line in Coconut source)
            if TYPE_CHECKING:  #27 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_sentinel  #27 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #27 (line in Coconut source)
                nat = _coconut_sentinel  #27 (line in Coconut source)
                w = _coconut_sentinel  #27 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("nat" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("nat")  #27 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #27 (line in Coconut source)
                _coconut_match_set_name_nat = _coconut_match_temp_2  #27 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_3  #27 (line in Coconut source)
                if not _coconut_match_kwargs:  #27 (line in Coconut source)
                    _coconut_match_check_1 = True  #27 (line in Coconut source)
            if _coconut_match_check_1:  #27 (line in Coconut source)
                nat = _coconut_match_set_name_nat  #27 (line in Coconut source)
                w = _coconut_match_set_name_w  #27 (line in Coconut source)
                if (defines)(w, "__cohoist__"):  #27 (line in Coconut source)

                    return _coconut_tail_call_of(method(w, "__cohoist__"))(nat)  #27 (line in Coconut source)
                else:  #27 (line in Coconut source)
                    _coconut_match_check_1 = False  #27 (line in Coconut source)

        if not _coconut_match_check_1:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #28 (line in Coconut source)
            if TYPE_CHECKING:  #28 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #28 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #28 (line in Coconut source)
                w = _coconut_sentinel  #28 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #28 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_4  #28 (line in Coconut source)
                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                    _coconut_match_check_1 = True  #28 (line in Coconut source)
            if _coconut_match_check_1:  #28 (line in Coconut source)
                w = _coconut_match_set_name_w  #28 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ComonadHoist", w)  #28 (line in Coconut source)



        if _coconut_match_check_1 is False:  #21 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cohoist:', _coconut_match_args, _coconut_match_kwargs)  #21 (line in Coconut source)




if TYPE_CHECKING:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def _inside(attribute: str, w: T.Any) -> T.Any:  #31 (line in Coconut source)
        """The first comonad in a stack of transformers that has an attribute, which is what it's found by."""  #31 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    @_coconut_match_params('0 attribute, w', {"attribute": 'str', "w": 'T.Any', "return": 'T.Any'})  #32 (line in Coconut source)
    def _inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)
        """The first comonad in a stack of transformers that has an attribute, which is what it's found by."""  #31 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #31 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #31 (line in Coconut source)
        while True:  #31 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #31 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)

            if TYPE_CHECKING:  #31 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #31 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #31 (line in Coconut source)
            if not _coconut_match_check_2:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
                if TYPE_CHECKING:  #34 (line in Coconut source)
                    _coconut_match_set_name_attribute = _coconut_sentinel  #34 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #34 (line in Coconut source)
                    attribute = _coconut_sentinel  #34 (line in Coconut source)
                    w = _coconut_sentinel  #34 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("attribute" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("attribute")  #34 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #34 (line in Coconut source)
                    _coconut_match_set_name_attribute = _coconut_match_temp_5  #34 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_6  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_2 = True  #34 (line in Coconut source)
                if _coconut_match_check_2:  #34 (line in Coconut source)
                    attribute = _coconut_match_set_name_attribute  #34 (line in Coconut source)
                    w = _coconut_match_set_name_w  #34 (line in Coconut source)
                    if (hasattr)(w, attribute):  #34 (line in Coconut source)

                        return w  #34 (line in Coconut source)
                    else:  #34 (line in Coconut source)
                        _coconut_match_check_2 = False  #34 (line in Coconut source)

            if not _coconut_match_check_2:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
                if TYPE_CHECKING:  #35 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
                    _coconut_match_set_name_attribute = _coconut_sentinel  #35 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #35 (line in Coconut source)
                    attribute = _coconut_sentinel  #35 (line in Coconut source)
                    w = _coconut_sentinel  #35 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("attribute" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("attribute")  #35 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #35 (line in Coconut source)
                    _coconut_match_set_name_attribute = _coconut_match_temp_7  #35 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_8  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_2 = True  #35 (line in Coconut source)
                if _coconut_match_check_2:  #35 (line in Coconut source)
                    attribute = _coconut_match_set_name_attribute  #35 (line in Coconut source)
                    w = _coconut_match_set_name_w  #35 (line in Coconut source)

                    try:  #35 (line in Coconut source)
                        _coconut_tre_check_0 = _inside is _coconut_recursive_func_0  #35 (line in Coconut source)
                    except _coconut.NameError:  #35 (line in Coconut source)
                        _coconut_tre_check_0 = False  #35 (line in Coconut source)
                    if _coconut_tre_check_0:  #35 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(attribute, lower(w))  #35 (line in Coconut source)
                        continue  #35 (line in Coconut source)
                    else:  #35 (line in Coconut source)
                        return _coconut_tail_call_of(_inside)(attribute, lower(w))  #35 (line in Coconut source)




            if _coconut_match_check_2 is False:  #31 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _inside:', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)
            return None  #31 (line in Coconut source)

    _coconut_recursive_func_0 = _inside  #31 (line in Coconut source)



__all__ = [  #38 (line in Coconut source)
    "lower",  #39 (line in Coconut source)
    "cohoist"]  #40 (line in Coconut source)
