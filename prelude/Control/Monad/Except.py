#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2913d334

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Control/Monad/Except.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Except: the MonadError class (as in Haskell's mtl), whose
throwError and catchError work in any monad that can fail with an error:

    Either e          throwError(e) == Left(e)
    Maybe             throwError(()) == Nothing
    IO                throwError(exc) raises exc (a string raises userError)
    Expected          throwError(exc) == Expected(error=exc)
    ExceptT e m       throwError(e) == throwE(e)
    StateT, ReaderT, WriterT over a MonadError: lifted to the inner monad

Instances: a static __throwError__(err) method and a __catchError__(self,
handler) method; transformers without __throwError__ lift it with __lift__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import asTypeOf  #20 (line in Coconut source)
from prelude.base.classes import Polymorphic  #20 (line in Coconut source)
from prelude.base.classes import Pure  #20 (line in Coconut source)
from prelude.base.classes import Deferred  #20 (line in Coconut source)
from prelude.base.classes import is_expected  #20 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.base.io import unIO  #30 (line in Coconut source)
from prelude.base.io import ioError  #30 (line in Coconut source)
from prelude.base.io import userError  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import withExceptT  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import mapExceptT  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import except_  # NOQA (re-exported)  #31 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def _throw_as(err: T.Any, example: T.Any) -> T.Any:  #40 (line in Coconut source)
        """throwError(err) at the type of example."""  #40 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    @_coconut_match_params('0 err, example', {"err": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #41 (line in Coconut source)
    def _throw_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
        """throwError(err) at the type of example."""  #40 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #40 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #40 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #40 (line in Coconut source)
        if TYPE_CHECKING:  #40 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #40 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #43 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                err = _coconut_sentinel  #43 (line in Coconut source)
                example = _coconut_sentinel  #43 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #43 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #43 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_0  #43 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #43 (line in Coconut source)
                    err = _coconut_match_set_name_err  #43 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #43 (line in Coconut source)
                    example = _coconut_match_set_name_example  #43 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(example, "__throwError__")):  #43 (line in Coconut source)
                _coconut_match_check_0 = False  #43 (line in Coconut source)

            if _coconut_match_check_0:  #43 (line in Coconut source)

                    if TYPE_CHECKING:  #43 (line in Coconut source)
                        assert (defines)(example, "__throwError__")  #43 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__throwError__"))(err)  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #44 (line in Coconut source)
                err = _coconut_sentinel  #44 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #44 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Left, Right)):  #44 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_args[0]  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #44 (line in Coconut source)
                    err = _coconut_match_set_name_err  #44 (line in Coconut source)

            if _coconut_match_check_0:  #44 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(err)  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
            if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Just, Nothing)):  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)

            if _coconut_match_check_0:  #45 (line in Coconut source)

                    return nothing  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                err = _coconut_sentinel  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #46 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[0], BaseException)) and ((isinstance)(_coconut_match_args[1], IO)):  #46 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_args[0]  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #46 (line in Coconut source)
                    err = _coconut_match_set_name_err  #46 (line in Coconut source)

            if _coconut_match_check_0:  #46 (line in Coconut source)

                    return _coconut_tail_call_of(ioError)(err)  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                err = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #47 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #47 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_args[0]  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #47 (line in Coconut source)
                    err = _coconut_match_set_name_err  #47 (line in Coconut source)

            if _coconut_match_check_0:  #47 (line in Coconut source)

                    return _coconut_tail_call_of(ioError)(userError(str(err)))  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #48 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                err = _coconut_sentinel  #48 (line in Coconut source)
                example = _coconut_sentinel  #48 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #48 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #48 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_3):  #48 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_2  #48 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #48 (line in Coconut source)
                    err = _coconut_match_set_name_err  #48 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #48 (line in Coconut source)
                    example = _coconut_match_set_name_example  #48 (line in Coconut source)

            if _coconut_match_check_0:  #48 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))(error=err)  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #49 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                err = _coconut_sentinel  #49 (line in Coconut source)
                example = _coconut_sentinel  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #49 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #49 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_4  #49 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #49 (line in Coconut source)
                    err = _coconut_match_set_name_err  #49 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #49 (line in Coconut source)
                    example = _coconut_match_set_name_example  #49 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(example, "__lift__")):  #49 (line in Coconut source)
                _coconut_match_check_0 = False  #49 (line in Coconut source)

            if _coconut_match_check_0:  #49 (line in Coconut source)

                    if TYPE_CHECKING:  #49 (line in Coconut source)
                        assert (defines)(example, "__lift__")  #49 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__lift__"))(ThrowError(err))  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                example = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #50 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #50 (line in Coconut source)
                    example = _coconut_match_set_name_example  #50 (line in Coconut source)

            if _coconut_match_check_0:  #50 (line in Coconut source)

                    raise TypeError("no MonadError instance for {_coconut_format_0}".format(_coconut_format_0=(type(example).__name__)))  #51 (line in Coconut source)



        if _coconut_match_check_0 is False:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _throw_as:', _coconut_match_args)  #40 (line in Coconut source)




class ThrowError(_coconut.collections.namedtuple("ThrowError", ('err',)), Polymorphic):  #54 (line in Coconut source)
    """
    throwError(err) before it knows what MonadError it's in; resolved
    using the __throwError__ method (see asTypeOf)
    """  #58 (line in Coconut source)

    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('err',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

    @_coconut_tco  #60 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #60 (line in Coconut source)
        return _coconut_tail_call_of(_throw_as)(self.err, example)  #60 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #62 (line in Coconut source)
        return self  #62 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #64 (line in Coconut source)
        return self  #64 (line in Coconut source)


    def __repr__(self) -> str:  #66 (line in Coconut source)
        return "throwError(" + repr(self.err) + ")"  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #66 (line in Coconut source)

def throwError(err: T.Any) -> T.Any:  #69 (line in Coconut source)
    """
    throwError :: MonadError e m => e -> m a
    """  #72 (line in Coconut source)
    return ThrowError(err)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwError)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _catch_io(m: IO, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #76 (line in Coconut source)
    return _coconut_tail_call_of(safe_call(unIO, m).handle(Exception, lambda e: unIO((asTypeOf)(handler(e), m))).unwrap)()  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_io)  #76 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def catchError(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #80 (line in Coconut source)
        """
    catchError :: MonadError e m => m a -> (e -> m a) -> m a
    -- runs handler on the error if m fails with one (catchError is
    --  overridden by the __catchError__ method)
    """  #80 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('0 m, handler', {"m": 'T.Any', "handler": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #85 (line in Coconut source)
    def catchError(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """
    catchError :: MonadError e m => m a -> (e -> m a) -> m a
    -- runs handler on the error if m fails with one (catchError is
    --  overridden by the __catchError__ method)
    """  #80 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #80 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #80 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #80 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
        if not _coconut_match_check_1:  #87 (line in Coconut source)
            if not TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_case_fact_0 = (1 <= _coconut_match_args_len <= 2)  #87 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], ThrowError)):  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #87 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #87 (line in Coconut source)
                if TYPE_CHECKING:  #87 (line in Coconut source)
                    err = _coconut_sentinel  #87 (line in Coconut source)
                    handler = _coconut_sentinel  #87 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, ThrowError):  #87 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, ThrowError, 'ThrowError', 1)  #87 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_8  #87 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #87 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_9[0]  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_1 = True  #87 (line in Coconut source)
                if _coconut_match_check_1:  #87 (line in Coconut source)
                    if _coconut_match_set_name_err is not _coconut_sentinel:  #87 (line in Coconut source)
                        err = _coconut_match_set_name_err  #87 (line in Coconut source)
                    if _coconut_match_set_name_handler is not _coconut_sentinel:  #87 (line in Coconut source)
                        handler = _coconut_match_set_name_handler  #87 (line in Coconut source)

            if _coconut_match_check_1:  #87 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(err)  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                m = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Pure):  #88 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #88 (line in Coconut source)
                    m = _coconut_match_set_name_m  #88 (line in Coconut source)

            if _coconut_match_check_1:  #88 (line in Coconut source)

                    return m  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #89 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                m = _coconut_sentinel  #89 (line in Coconut source)
                handler = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #89 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #89 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, Polymorphic):  #89 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_10  #89 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_11  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #89 (line in Coconut source)
                    m = _coconut_match_set_name_m  #89 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #89 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #89 (line in Coconut source)

            if _coconut_match_check_1:  #89 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, _coconut_complex_partial(catchError, {1: handler}, 2, ()))  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #90 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                m = _coconut_sentinel  #90 (line in Coconut source)
                handler = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #90 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #90 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_12  #90 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_13  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #90 (line in Coconut source)
                    m = _coconut_match_set_name_m  #90 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #90 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #90 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(m, "__catchError__")):  #90 (line in Coconut source)
                _coconut_match_check_1 = False  #90 (line in Coconut source)

            if _coconut_match_check_1:  #90 (line in Coconut source)

                    if TYPE_CHECKING:  #90 (line in Coconut source)
                        assert (defines)(m, "__catchError__")  #90 (line in Coconut source)
                    return _coconut_tail_call_of(method(m, "__catchError__"))(handler)  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Left)):  #91 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #91 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #91 (line in Coconut source)
                if TYPE_CHECKING:  #91 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                    err = _coconut_sentinel  #91 (line in Coconut source)
                    handler = _coconut_sentinel  #91 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #91 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Left):  #91 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1)  #91 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_15  #91 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #91 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_16[0]  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_1 = True  #91 (line in Coconut source)
                if _coconut_match_check_1:  #91 (line in Coconut source)
                    if _coconut_match_set_name_err is not _coconut_sentinel:  #91 (line in Coconut source)
                        err = _coconut_match_set_name_err  #91 (line in Coconut source)
                    if _coconut_match_set_name_handler is not _coconut_sentinel:  #91 (line in Coconut source)
                        handler = _coconut_match_set_name_handler  #91 (line in Coconut source)

            if _coconut_match_check_1:  #91 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(err)  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #92 (line in Coconut source)
                if TYPE_CHECKING:  #92 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                    handler = _coconut_sentinel  #92 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #92 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Nothing):  #92 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Nothing, 'Nothing', 0)  #92 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_18  #92 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_1 = True  #92 (line in Coconut source)
                if _coconut_match_check_1:  #92 (line in Coconut source)
                    if _coconut_match_set_name_handler is not _coconut_sentinel:  #92 (line in Coconut source)
                        handler = _coconut_match_set_name_handler  #92 (line in Coconut source)

            if _coconut_match_check_1:  #92 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(())  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                m = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Right, Just)):  #93 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #93 (line in Coconut source)
                    m = _coconut_match_set_name_m  #93 (line in Coconut source)

            if _coconut_match_check_1:  #93 (line in Coconut source)

                    return m  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #94 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #94 (line in Coconut source)
                m = _coconut_sentinel  #94 (line in Coconut source)
                handler = _coconut_sentinel  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #94 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #94 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, IO):  #94 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_20  #94 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_21  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #94 (line in Coconut source)
                    m = _coconut_match_set_name_m  #94 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #94 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #94 (line in Coconut source)

            if _coconut_match_check_1:  #94 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(lambda: _catch_io(m, handler))  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #95 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                m = _coconut_sentinel  #95 (line in Coconut source)
                handler = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #95 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #95 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_22):  #95 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_22  #95 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_23  #95 (line in Coconut source)
                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                        _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #95 (line in Coconut source)
                    m = _coconut_match_set_name_m  #95 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #95 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #95 (line in Coconut source)

            if _coconut_match_check_1:  #95 (line in Coconut source)

                    if m:  #95 (line in Coconut source)
                        return m  #95 (line in Coconut source)
                    return _coconut_tail_call_of(handler)(m.error)  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                m = _coconut_sentinel  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #96 (line in Coconut source)
                    m = _coconut_match_set_name_m  #96 (line in Coconut source)

            if _coconut_match_check_1:  #96 (line in Coconut source)

                    raise TypeError("no MonadError instance for {_coconut_format_0}".format(_coconut_format_0=(type(m).__name__)))  #97 (line in Coconut source)



        if _coconut_match_check_1 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def catchError:', _coconut_match_args)  #80 (line in Coconut source)




@_coconut_tco  #100 (line in Coconut source)
def handleError(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #100 (line in Coconut source)
    """
    handleError :: MonadError e m => (e -> m a) -> m a -> m a
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, handler)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleError)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def liftEither(e: Either[T.Any, T.Any]) -> T.Any:  #107 (line in Coconut source)
    """
    liftEither :: MonadError e m => Either e a -> m a
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwError, pure, e)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftEither)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def tryError(m: T.Any) -> T.Any:  #114 (line in Coconut source)
    """
    tryError :: MonadError e m => m a -> m (Either e a)
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(fmap(Right, m), lambda e: pure(Left(e)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryError)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def withError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #121 (line in Coconut source)
    """
    withError :: MonadError e m => (e -> e) -> m a -> m a
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, lambda e: throwError(func(e)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withError)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def mapError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #128 (line in Coconut source)
    """
    mapError :: (MonadError e m, MonadError e' n) => (m (Either e a) -> n (Either e' b)) -> m a -> n b
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(tryError(m)), liftEither)  #132 (line in Coconut source)


# Except e = ExceptT e Identity:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapError)  #128 (line in Coconut source)


Except = ExceptT  #137 (line in Coconut source)


def runExcept(m: T.Any) -> Either[T.Any, T.Any]:  #140 (line in Coconut source)
    """
    runExcept :: Except e a -> Either e a
    """  #143 (line in Coconut source)
    result = runExceptT(m)  #144 (line in Coconut source)
    _coconut_match_to_0 = result  #145 (line in Coconut source)
    _coconut_match_check_2 = False  #145 (line in Coconut source)
    _coconut_match_set_name_ea = _coconut_sentinel  #145 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        ea = _coconut_sentinel  #145 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Pure):  #145 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_to_0, Pure, 'Pure', 1)  #145 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #145 (line in Coconut source)
            _coconut_match_set_name_ea = _coconut_match_temp_24[0]  #145 (line in Coconut source)
            _coconut_match_check_2 = True  #145 (line in Coconut source)
    if _coconut_match_check_2:  #145 (line in Coconut source)
        if _coconut_match_set_name_ea is not _coconut_sentinel:  #145 (line in Coconut source)
            ea = _coconut_match_set_name_ea  #145 (line in Coconut source)
    if _coconut_match_check_2:  #145 (line in Coconut source)
        return ea  #146 (line in Coconut source)
    return result  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExcept)  #140 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def withExcept(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #150 (line in Coconut source)
    """
    withExcept :: (e -> e') -> Except e a -> Except e' a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(withExceptT)(func, m)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExcept)  #150 (line in Coconut source)


__all__ = ["ThrowError", "throwError", "catchError", "handleError", "liftEither", "tryError", "withError", "mapError", "Except", "ExceptT", "runExcept", "runExceptT", "withExcept", "withExceptT", "mapExceptT", "except_"]  #157 (line in Coconut source)
