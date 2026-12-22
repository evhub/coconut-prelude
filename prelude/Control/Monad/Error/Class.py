#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7954e60

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Control/Monad/Error/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Error.Class: the MonadError class (as in Haskell's mtl), whose
throwError and catchError work in any monad that can fail with an error:

    Either e          throwError(e) == Left(e)
    Maybe             throwError(()) == Nothing
    IO                throwError(exc) raises exc (a string raises userError)
    Expected          throwError(exc) == Expected(error=exc)
    ExceptT e m       throwError(e) == throwE(e)
    the other transformers over a MonadError: lifted to the inner monad

Instances: a static __throwError__(err) method and a __catchError__(self,
handler) method; transformers without __throwError__ lift it with __lift__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from prelude.Control.Monad.Trans.Control import _lift_catch  #31 (line in Coconut source)


class MonadError(T.Protocol):  #34 (line in Coconut source)
    """
    class Monad m => MonadError e m | m -> e where
        throwError :: e -> m a
        catchError :: m a -> (e -> m a) -> m a
    """  #39 (line in Coconut source)
    @staticmethod  #40 (line in Coconut source)
    def __throwError__(err: T.Any, /) -> T.Any:  #41 (line in Coconut source)
        ...  #41 (line in Coconut source)


    def __catchError__(self, handler: T.Any, /) -> T.Any:  #43 (line in Coconut source)
        ...  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def _throw_as(err: T.Any, example: T.Any) -> T.Any:  #46 (line in Coconut source)
        """throwError(err) at the type of example."""  #46 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('0 err, example', {"err": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #47 (line in Coconut source)
    def _throw_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """throwError(err) at the type of example."""  #46 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #46 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #46 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #46 (line in Coconut source)
        if TYPE_CHECKING:  #46 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #46 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #49 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                err = _coconut_sentinel  #49 (line in Coconut source)
                example = _coconut_sentinel  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #49 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #49 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_0  #49 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #49 (line in Coconut source)
                    err = _coconut_match_set_name_err  #49 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #49 (line in Coconut source)
                    example = _coconut_match_set_name_example  #49 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(example, "__throwError__")):  #49 (line in Coconut source)
                _coconut_match_check_0 = False  #49 (line in Coconut source)

            if _coconut_match_check_0:  #49 (line in Coconut source)

                    if TYPE_CHECKING:  #49 (line in Coconut source)
                        assert (defines)(example, "__throwError__")  #49 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__throwError__"))(err)  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                err = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Left, Right)):  #50 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_args[0]  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #50 (line in Coconut source)
                    err = _coconut_match_set_name_err  #50 (line in Coconut source)

            if _coconut_match_check_0:  #50 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(err)  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
            if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Just, Nothing)):  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_0 = True  #51 (line in Coconut source)

            if _coconut_match_check_0:  #51 (line in Coconut source)

                    return nothing  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                err = _coconut_sentinel  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[0], BaseException)) and ((isinstance)(_coconut_match_args[1], IO)):  #52 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_args[0]  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #52 (line in Coconut source)
                    err = _coconut_match_set_name_err  #52 (line in Coconut source)

            if _coconut_match_check_0:  #52 (line in Coconut source)

                    return _coconut_tail_call_of(ioError)(err)  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                err = _coconut_sentinel  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #53 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_args[0]  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #53 (line in Coconut source)
                    err = _coconut_match_set_name_err  #53 (line in Coconut source)

            if _coconut_match_check_0:  #53 (line in Coconut source)

                    return _coconut_tail_call_of(ioError)(userError(str(err)))  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #54 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #54 (line in Coconut source)
                err = _coconut_sentinel  #54 (line in Coconut source)
                example = _coconut_sentinel  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #54 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #54 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_3):  #54 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_2  #54 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #54 (line in Coconut source)
                    err = _coconut_match_set_name_err  #54 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #54 (line in Coconut source)
                    example = _coconut_match_set_name_example  #54 (line in Coconut source)

            if _coconut_match_check_0:  #54 (line in Coconut source)

                    return _coconut_tail_call_of(type(example))(error=err)  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #55 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #55 (line in Coconut source)
                err = _coconut_sentinel  #55 (line in Coconut source)
                example = _coconut_sentinel  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #55 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #55 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_4  #55 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                if _coconut_match_set_name_err is not _coconut_sentinel:  #55 (line in Coconut source)
                    err = _coconut_match_set_name_err  #55 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #55 (line in Coconut source)
                    example = _coconut_match_set_name_example  #55 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(example, "__lift__")):  #55 (line in Coconut source)
                _coconut_match_check_0 = False  #55 (line in Coconut source)

            if _coconut_match_check_0:  #55 (line in Coconut source)

                    if TYPE_CHECKING:  #55 (line in Coconut source)
                        assert (defines)(example, "__lift__")  #55 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__lift__"))(ThrowError(err))  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
                example = _coconut_sentinel  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #56 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #56 (line in Coconut source)
                    example = _coconut_match_set_name_example  #56 (line in Coconut source)

            if _coconut_match_check_0:  #56 (line in Coconut source)

                    raise TypeError("no MonadError instance for {_coconut_format_0}".format(_coconut_format_0=(type(example).__name__)))  #57 (line in Coconut source)



        if _coconut_match_check_0 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _throw_as:', _coconut_match_args)  #46 (line in Coconut source)




class ThrowError(_coconut.collections.namedtuple("ThrowError", ('err',)), Polymorphic):  #60 (line in Coconut source)
    """
    throwError(err) before it knows what MonadError it's in; resolved
    using the __throwError__ method (see asTypeOf)
    """  #64 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('err',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    @_coconut_tco  #66 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #66 (line in Coconut source)
        return _coconut_tail_call_of(_throw_as)(self.err, example)  #66 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #68 (line in Coconut source)
        return self  #68 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #70 (line in Coconut source)
        return self  #70 (line in Coconut source)


    def __repr__(self) -> str:  #72 (line in Coconut source)
        return "throwError(" + repr(self.err) + ")"  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #72 (line in Coconut source)

def throwError(err: T.Any) -> T.Any:  #75 (line in Coconut source)
    """
    throwError :: MonadError e m => e -> m a
    """  #78 (line in Coconut source)
    return ThrowError(err)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwError)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _catch_io(m: IO, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #82 (line in Coconut source)
    return _coconut_tail_call_of(safe_call(unIO, m).handle(Exception, lambda e: unIO((asTypeOf)(handler(e), m))).unwrap)()  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_io)  #82 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def catchError(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #86 (line in Coconut source)
        """
    catchError :: MonadError e m => m a -> (e -> m a) -> m a
    -- runs handler on the error if m fails with one (catchError is
    --  overridden by the __catchError__ method)
    """  #86 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('0 m, handler', {"m": 'T.Any', "handler": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #91 (line in Coconut source)
    def catchError(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """
    catchError :: MonadError e m => m a -> (e -> m a) -> m a
    -- runs handler on the error if m fails with one (catchError is
    --  overridden by the __catchError__ method)
    """  #86 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #86 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #86 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #86 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if not TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_case_fact_0 = (1 <= _coconut_match_args_len <= 2)  #93 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], ThrowError)):  #93 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #93 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #93 (line in Coconut source)
                if TYPE_CHECKING:  #93 (line in Coconut source)
                    err = _coconut_sentinel  #93 (line in Coconut source)
                    handler = _coconut_sentinel  #93 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #93 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #93 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, ThrowError):  #93 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, ThrowError, 'ThrowError', 1)  #93 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_8  #93 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #93 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_9[0]  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_1 = True  #93 (line in Coconut source)
                if _coconut_match_check_1:  #93 (line in Coconut source)
                    if _coconut_match_set_name_err is not _coconut_sentinel:  #93 (line in Coconut source)
                        err = _coconut_match_set_name_err  #93 (line in Coconut source)
                    if _coconut_match_set_name_handler is not _coconut_sentinel:  #93 (line in Coconut source)
                        handler = _coconut_match_set_name_handler  #93 (line in Coconut source)

            if _coconut_match_check_1:  #93 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(err)  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #94 (line in Coconut source)
                m = _coconut_sentinel  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Pure):  #94 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #94 (line in Coconut source)
                    m = _coconut_match_set_name_m  #94 (line in Coconut source)

            if _coconut_match_check_1:  #94 (line in Coconut source)

                    return m  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #95 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                m = _coconut_sentinel  #95 (line in Coconut source)
                handler = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #95 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #95 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, Polymorphic):  #95 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_10  #95 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_11  #95 (line in Coconut source)
                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                        _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #95 (line in Coconut source)
                    m = _coconut_match_set_name_m  #95 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #95 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #95 (line in Coconut source)

            if _coconut_match_check_1:  #95 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, _coconut_complex_partial(catchError, {1: handler}, 2, ()))  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #96 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                m = _coconut_sentinel  #96 (line in Coconut source)
                handler = _coconut_sentinel  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #96 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #96 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_12  #96 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_13  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #96 (line in Coconut source)
                    m = _coconut_match_set_name_m  #96 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #96 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #96 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(m, "__catchError__")):  #96 (line in Coconut source)
                _coconut_match_check_1 = False  #96 (line in Coconut source)

            if _coconut_match_check_1:  #96 (line in Coconut source)

                    if TYPE_CHECKING:  #96 (line in Coconut source)
                        assert (defines)(m, "__catchError__")  #96 (line in Coconut source)
                    return _coconut_tail_call_of(method(m, "__catchError__"))(handler)  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #97 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #97 (line in Coconut source)
                m = _coconut_sentinel  #97 (line in Coconut source)
                handler = _coconut_sentinel  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #97 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #97 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_14  #97 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_15  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #97 (line in Coconut source)
                    m = _coconut_match_set_name_m  #97 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #97 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #97 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(m, "__controlT__")):  #97 (line in Coconut source)
                _coconut_match_check_1 = False  #97 (line in Coconut source)

            if _coconut_match_check_1:  #97 (line in Coconut source)

                    if TYPE_CHECKING:  #97 (line in Coconut source)
                        assert (defines)(m, "__controlT__")  #97 (line in Coconut source)
                    return _coconut_tail_call_of(_lift_catch)(m, catchError, m, handler)  #97 (line in Coconut source)

        if not _coconut_match_check_1:  #98 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Left)):  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #98 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
                    err = _coconut_sentinel  #98 (line in Coconut source)
                    handler = _coconut_sentinel  #98 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #98 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Left):  #98 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  #98 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_17  #98 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #98 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_18[0]  #98 (line in Coconut source)
                            if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                _coconut_match_check_1 = True  #98 (line in Coconut source)
                if _coconut_match_check_1:  #98 (line in Coconut source)
                    if _coconut_match_set_name_err is not _coconut_sentinel:  #98 (line in Coconut source)
                        err = _coconut_match_set_name_err  #98 (line in Coconut source)
                    if _coconut_match_set_name_handler is not _coconut_sentinel:  #98 (line in Coconut source)
                        handler = _coconut_match_set_name_handler  #98 (line in Coconut source)

            if _coconut_match_check_1:  #98 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(err)  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_sentinel  #99 (line in Coconut source)
                if TYPE_CHECKING:  #99 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #99 (line in Coconut source)
                    handler = _coconut_sentinel  #99 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #99 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #99 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Nothing):  #99 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0)  #99 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_20  #99 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #99 (line in Coconut source)
                            if not _coconut_match_kwargs:  #99 (line in Coconut source)
                                _coconut_match_check_1 = True  #99 (line in Coconut source)
                if _coconut_match_check_1:  #99 (line in Coconut source)
                    if _coconut_match_set_name_handler is not _coconut_sentinel:  #99 (line in Coconut source)
                        handler = _coconut_match_set_name_handler  #99 (line in Coconut source)

            if _coconut_match_check_1:  #99 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(())  #99 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                m = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Right, Just)):  #100 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #100 (line in Coconut source)
                    m = _coconut_match_set_name_m  #100 (line in Coconut source)

            if _coconut_match_check_1:  #100 (line in Coconut source)

                    return m  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #101 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                m = _coconut_sentinel  #101 (line in Coconut source)
                handler = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #101 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #101 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, IO):  #101 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_22  #101 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_23  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #101 (line in Coconut source)
                    m = _coconut_match_set_name_m  #101 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #101 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #101 (line in Coconut source)

            if _coconut_match_check_1:  #101 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(lambda: _catch_io(m, handler))  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #102 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut_sentinel  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                m = _coconut_sentinel  #102 (line in Coconut source)
                handler = _coconut_sentinel  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #102 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #102 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_24):  #102 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_24  #102 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_25  #102 (line in Coconut source)
                    if not _coconut_match_kwargs:  #102 (line in Coconut source)
                        _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #102 (line in Coconut source)
                    m = _coconut_match_set_name_m  #102 (line in Coconut source)
                if _coconut_match_set_name_handler is not _coconut_sentinel:  #102 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #102 (line in Coconut source)

            if _coconut_match_check_1:  #102 (line in Coconut source)

                    if m:  #102 (line in Coconut source)
                        return m  #102 (line in Coconut source)
                    return _coconut_tail_call_of(handler)(m.error)  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                m = _coconut_sentinel  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #103 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #103 (line in Coconut source)
                    m = _coconut_match_set_name_m  #103 (line in Coconut source)

            if _coconut_match_check_1:  #103 (line in Coconut source)

                    raise TypeError("no MonadError instance for {_coconut_format_0}".format(_coconut_format_0=(type(m).__name__)))  #104 (line in Coconut source)



        if _coconut_match_check_1 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def catchError:', _coconut_match_args)  #86 (line in Coconut source)




@_coconut_tco  #107 (line in Coconut source)
def handleError(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #107 (line in Coconut source)
    """
    handleError :: MonadError e m => (e -> m a) -> m a -> m a
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, handler)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleError)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def liftEither(e: Either[T.Any, T.Any]) -> T.Any:  #114 (line in Coconut source)
    """
    liftEither :: MonadError e m => Either e a -> m a
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwError, pure, e)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftEither)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def tryError(m: T.Any) -> T.Any:  #121 (line in Coconut source)
    """
    tryError :: MonadError e m => m a -> m (Either e a)
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(fmap(Right, m), lambda e: pure(Left(e)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryError)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def withError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #128 (line in Coconut source)
    """
    withError :: MonadError e m => (e -> e) -> m a -> m a
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, lambda e: throwError(func(e)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withError)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def onError(m: T.Any, handler: T.Any) -> T.Any:  #135 (line in Coconut source)
    """
    onError :: MonadError e m => m a -> m b -> m a
    -- runs handler, and then fails with m's error (or handler's, if it has
    --  one), if m fails
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, lambda err: (bind)(handler, (lambda _: throwError(err))))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onError)  #135 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def modifyError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    modifyError :: MonadError e' m => (e -> e') -> ExceptT e m a -> m a
    -- runs an ExceptT, throwing its error, modified by func, in the inner
    --  monad
    """  #149 (line in Coconut source)
    from prelude.Control.Monad.Trans.Except import runExceptT  #150 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runExceptT(m), _coconut_partial(either, _coconut_base_compose(func, (throwError, 0, False)), pure))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyError)  #144 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def mapError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #154 (line in Coconut source)
    """
    mapError :: (MonadError e m, MonadError e' n) => (m (Either e a) -> n (Either e' b)) -> m a -> n b
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(tryError(m)), liftEither)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapError)  #154 (line in Coconut source)


__all__ = ["MonadError", "ThrowError", "throwError", "catchError", "handleError", "liftEither", "tryError", "withError", "mapError", "onError", "modifyError"]  #161 (line in Coconut source)
