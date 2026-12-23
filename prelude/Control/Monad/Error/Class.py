#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7822797f

# Compiled with Coconut version 3.4.0-post_dev34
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
from prelude.base.classes import Generalizable  #20 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import asTypeOf  #20 (line in Coconut source)
from prelude.base.classes import Polymorphic  #20 (line in Coconut source)
from prelude.base.classes import Pure  #20 (line in Coconut source)
from prelude.base.classes import Deferred  #20 (line in Coconut source)
from prelude.base.classes import is_expected  #20 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.io import unIO  #31 (line in Coconut source)
from prelude.base.io import ioError  #31 (line in Coconut source)
from prelude.base.io import userError  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #32 (line in Coconut source)


class MonadError(T.Protocol):  #35 (line in Coconut source)
    """
    class Monad m => MonadError e m | m -> e where
        throwError :: e -> m a
        catchError :: m a -> (e -> m a) -> m a
    """  #40 (line in Coconut source)
    @staticmethod  #41 (line in Coconut source)
    def __throwError__(err: T.Any, /) -> T.Any:  #42 (line in Coconut source)
        ...  #42 (line in Coconut source)


    def __catchError__(self, handler: T.Any, /) -> T.Any:  #44 (line in Coconut source)
        ...  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #44 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def _throw_as(err: T.Any, example: T.Any) -> T.Any:  #47 (line in Coconut source)
        """throwError(err) at the type of example."""  #47 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    @_coconut_match_params('0 err, example', {"err": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #48 (line in Coconut source)
    def _throw_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
        """throwError(err) at the type of example."""  #47 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

        if TYPE_CHECKING:  #47 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #47 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #47 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #50 (line in Coconut source)
                err = _coconut_sentinel  #50 (line in Coconut source)
                example = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #50 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #50 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_0  #50 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                err = _coconut_match_set_name_err  #50 (line in Coconut source)
                example = _coconut_match_set_name_example  #50 (line in Coconut source)
                if (defines)(example, "__throwError__"):  #50 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__throwError__"))(err)  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut_match_check_0 = False  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #51 (line in Coconut source)
                err = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_args[0]  #51 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Left, Right)):  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                err = _coconut_match_set_name_err  #51 (line in Coconut source)

                return _coconut_tail_call_of(Left)(err)  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
            if _coconut_match_args_len == 2:  #52 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], (Just, Nothing)):  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)

                return nothing  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #53 (line in Coconut source)
                err = _coconut_sentinel  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], BaseException):  #53 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_args[0]  #53 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[1], IO):  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                err = _coconut_match_set_name_err  #53 (line in Coconut source)

                return _coconut_tail_call_of(ioError)(err)  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #54 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #54 (line in Coconut source)
                err = _coconut_sentinel  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_args[0]  #54 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                err = _coconut_match_set_name_err  #54 (line in Coconut source)

                return _coconut_tail_call_of(ioError)(userError(str(err)))  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #55 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #55 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #55 (line in Coconut source)
                err = _coconut_sentinel  #55 (line in Coconut source)
                example = _coconut_sentinel  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #55 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #55 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2  #55 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_3):  #55 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                err = _coconut_match_set_name_err  #55 (line in Coconut source)
                example = _coconut_match_set_name_example  #55 (line in Coconut source)

                return _coconut_tail_call_of(type(example))(error=err)  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #56 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #56 (line in Coconut source)
                err = _coconut_sentinel  #56 (line in Coconut source)
                example = _coconut_sentinel  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #56 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #56 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_4  #56 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                err = _coconut_match_set_name_err  #56 (line in Coconut source)
                example = _coconut_match_set_name_example  #56 (line in Coconut source)
                if (defines)(example, "__lift__"):  #56 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(ThrowError(err))  #56 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_0 = False  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #57 (line in Coconut source)
                example = _coconut_sentinel  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #57 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                example = _coconut_match_set_name_example  #57 (line in Coconut source)

                raise TypeError(f"no MonadError instance for {type(example).__name__}")  #58 (line in Coconut source)



        if _coconut_match_check_0 is False:  #47 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _throw_as:', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




class ThrowError(_coconut.collections.namedtuple("ThrowError", ('err',)), Polymorphic):  #61 (line in Coconut source)
    """
    throwError(err) before it knows what MonadError it's in; resolved
    using the __throwError__ method (see asTypeOf)
    """  #65 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('err',)  #61 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(_throw_as)(self.err, example)  #67 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #69 (line in Coconut source)
        return self  #69 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #71 (line in Coconut source)
        return self  #71 (line in Coconut source)


    def __repr__(self) -> str:  #73 (line in Coconut source)
        return "throwError(" + repr(self.err) + ")"  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err',))  #73 (line in Coconut source)

def throwError(err: T.Any) -> T.Any:  #76 (line in Coconut source)
    """
    throwError :: MonadError e m => e -> m a
    """  #79 (line in Coconut source)
    return ThrowError(err)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwError)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _catch_io(m: IO, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #83 (line in Coconut source)
    return _coconut_tail_call_of(safe_call(unIO, m).handle(Exception, lambda e: unIO((asTypeOf)(handler(e), m))).unwrap)()  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_io)  #83 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def catchError(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #87 (line in Coconut source)
        """
    catchError :: MonadError e m => m a -> (e -> m a) -> m a
    -- runs handler on the error if m fails with one (catchError is
    --  overridden by the __catchError__ method)
    """  #87 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 m, handler', {"m": 'T.Any', "handler": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #92 (line in Coconut source)
    def catchError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    catchError :: MonadError e m => m a -> (e -> m a) -> m a
    -- runs handler on the error if m fails with one (catchError is
    --  overridden by the __catchError__ method)
    """  #87 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #87 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #87 (line in Coconut source)
        while True:  #87 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #87 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #87 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
            if not _coconut_match_check_1:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
                if TYPE_CHECKING:  #94 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_sentinel  #94 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_sentinel  #94 (line in Coconut source)
                    err = _coconut_sentinel  #94 (line in Coconut source)
                    handler = _coconut_sentinel  #94 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #94 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, ThrowError):  #94 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, ThrowError, 'ThrowError', 1)  #94 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_8  #94 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #94 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_9[0]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_1 = True  #94 (line in Coconut source)
                if _coconut_match_check_1:  #94 (line in Coconut source)
                    err = _coconut_match_set_name_err  #94 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #94 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(err)  #94 (line in Coconut source)

            if not _coconut_match_check_1:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
                if TYPE_CHECKING:  #95 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #95 (line in Coconut source)
                    m = _coconut_sentinel  #95 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Pure):  #95 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_args[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
                if _coconut_match_check_1:  #95 (line in Coconut source)
                    m = _coconut_match_set_name_m  #95 (line in Coconut source)

                    return m  #95 (line in Coconut source)

            if not _coconut_match_check_1:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
                if TYPE_CHECKING:  #96 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #96 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_sentinel  #96 (line in Coconut source)
                    m = _coconut_sentinel  #96 (line in Coconut source)
                    handler = _coconut_sentinel  #96 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #96 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #96 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, Polymorphic):  #96 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_10  #96 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_11  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
                if _coconut_match_check_1:  #96 (line in Coconut source)
                    m = _coconut_match_set_name_m  #96 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #96 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, _coconut_complex_partial(catchError, {1: handler}, 2, ()))  #96 (line in Coconut source)

            if not _coconut_match_check_1:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if TYPE_CHECKING:  #97 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #97 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #97 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_sentinel  #97 (line in Coconut source)
                    m = _coconut_sentinel  #97 (line in Coconut source)
                    handler = _coconut_sentinel  #97 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #97 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #97 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_12  #97 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_13  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_1 = True  #97 (line in Coconut source)
                if _coconut_match_check_1:  #97 (line in Coconut source)
                    m = _coconut_match_set_name_m  #97 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #97 (line in Coconut source)
                    if (defines)(m, "__catchError__"):  #97 (line in Coconut source)

                        return _coconut_tail_call_of(method(m, "__catchError__"))(handler)  #97 (line in Coconut source)
                    else:  #97 (line in Coconut source)
                        _coconut_match_check_1 = False  #97 (line in Coconut source)

            if not _coconut_match_check_1:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #98 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_sentinel  #98 (line in Coconut source)
                    m = _coconut_sentinel  #98 (line in Coconut source)
                    handler = _coconut_sentinel  #98 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #98 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #98 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_14  #98 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_15  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_1 = True  #98 (line in Coconut source)
                if _coconut_match_check_1:  #98 (line in Coconut source)
                    m = _coconut_match_set_name_m  #98 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #98 (line in Coconut source)
                    if (defines)(m, "__controlT__"):  #98 (line in Coconut source)

                        return _coconut_tail_call_of(_lift_catch)(m, catchError, m, handler)  #98 (line in Coconut source)
                    else:  #98 (line in Coconut source)
                        _coconut_match_check_1 = False  #98 (line in Coconut source)

            if not _coconut_match_check_1:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                if TYPE_CHECKING:  #99 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #99 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #99 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_sentinel  #99 (line in Coconut source)
                    m = _coconut_sentinel  #99 (line in Coconut source)
                    handler = _coconut_sentinel  #99 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #99 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #99 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, Generalizable):  #99 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_16  #99 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_17  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
                if _coconut_match_check_1:  #99 (line in Coconut source)
                    m = _coconut_match_set_name_m  #99 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #99 (line in Coconut source)

                    try:  #99 (line in Coconut source)
                        _coconut_tre_check_0 = catchError is _coconut_recursive_func_0  #99 (line in Coconut source)
                    except _coconut.NameError:  #99 (line in Coconut source)
                        _coconut_tre_check_0 = False  #99 (line in Coconut source)
                    if _coconut_tre_check_0:  #99 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(m.generalize(), handler)  #99 (line in Coconut source)
                        continue  #99 (line in Coconut source)
                    else:  #99 (line in Coconut source)
                        return _coconut_tail_call_of(catchError)(m.generalize(), handler)  #99 (line in Coconut source)


            if not _coconut_match_check_1:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
                if TYPE_CHECKING:  #100 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_sentinel  #100 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_sentinel  #100 (line in Coconut source)
                    err = _coconut_sentinel  #100 (line in Coconut source)
                    handler = _coconut_sentinel  #100 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #100 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Left):  #100 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Left, 'Left', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_19  #100 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_20[0]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_1 = True  #100 (line in Coconut source)
                if _coconut_match_check_1:  #100 (line in Coconut source)
                    err = _coconut_match_set_name_err  #100 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #100 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(err)  #100 (line in Coconut source)

            if not _coconut_match_check_1:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
                if TYPE_CHECKING:  #101 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_sentinel  #101 (line in Coconut source)
                    handler = _coconut_sentinel  #101 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #101 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #101 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Nothing):  #101 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_22  #101 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_1 = True  #101 (line in Coconut source)
                if _coconut_match_check_1:  #101 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #101 (line in Coconut source)

                    return _coconut_tail_call_of(handler)(())  #101 (line in Coconut source)

            if not _coconut_match_check_1:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
                if TYPE_CHECKING:  #102 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #102 (line in Coconut source)
                    m = _coconut_sentinel  #102 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #102 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], (Right, Just)):  #102 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_args[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_1 = True  #102 (line in Coconut source)
                if _coconut_match_check_1:  #102 (line in Coconut source)
                    m = _coconut_match_set_name_m  #102 (line in Coconut source)

                    return m  #102 (line in Coconut source)

            if not _coconut_match_check_1:  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
                if TYPE_CHECKING:  #103 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #103 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_sentinel  #103 (line in Coconut source)
                    m = _coconut_sentinel  #103 (line in Coconut source)
                    handler = _coconut_sentinel  #103 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #103 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #103 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, IO):  #103 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_24  #103 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_25  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                if _coconut_match_check_1:  #103 (line in Coconut source)
                    m = _coconut_match_set_name_m  #103 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #103 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(lambda: _catch_io(m, handler))  #103 (line in Coconut source)

            if not _coconut_match_check_1:  #104 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
                if TYPE_CHECKING:  #104 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #104 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_sentinel  #104 (line in Coconut source)
                    m = _coconut_sentinel  #104 (line in Coconut source)
                    handler = _coconut_sentinel  #104 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #104 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #104 (line in Coconut source)
                    if (is_expected)(_coconut_match_temp_26):  #104 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_26  #104 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_27  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
                if _coconut_match_check_1:  #104 (line in Coconut source)
                    m = _coconut_match_set_name_m  #104 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #104 (line in Coconut source)

                    if m:  #104 (line in Coconut source)
                        return m  #104 (line in Coconut source)
                    return _coconut_tail_call_of(handler)(m.error)  #104 (line in Coconut source)

            if not _coconut_match_check_1:  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
                if TYPE_CHECKING:  #105 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #105 (line in Coconut source)
                    m = _coconut_sentinel  #105 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_1 = True  #105 (line in Coconut source)
                if _coconut_match_check_1:  #105 (line in Coconut source)
                    m = _coconut_match_set_name_m  #105 (line in Coconut source)

                    raise TypeError(f"no MonadError instance for {type(m).__name__}")  #106 (line in Coconut source)



            if _coconut_match_check_1 is False:  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def catchError:', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
            return None  #87 (line in Coconut source)

    _coconut_recursive_func_0 = catchError  #87 (line in Coconut source)



@_coconut_tco  #109 (line in Coconut source)
def handleError(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #109 (line in Coconut source)
    """
    handleError :: MonadError e m => (e -> m a) -> m a -> m a
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, handler)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleError)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def liftEither(e: Either[T.Any, T.Any]) -> T.Any:  #116 (line in Coconut source)
    """
    liftEither :: MonadError e m => Either e a -> m a
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwError, pure, e)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftEither)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def tryError(m: T.Any) -> T.Any:  #123 (line in Coconut source)
    """
    tryError :: MonadError e m => m a -> m (Either e a)
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(fmap(Right, m), lambda e: pure(Left(e)))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryError)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def withError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #130 (line in Coconut source)
    """
    withError :: MonadError e m => (e -> e) -> m a -> m a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, lambda e: throwError(func(e)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withError)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def onError(m: T.Any, handler: T.Any) -> T.Any:  #137 (line in Coconut source)
    """
    onError :: MonadError e m => m a -> m b -> m a
    -- runs handler, and then fails with m's error (or handler's, if it has
    --  one), if m fails
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, lambda err: (bind)(handler, (lambda _: throwError(err))))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onError)  #137 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def modifyError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    modifyError :: MonadError e' m => (e -> e') -> ExceptT e m a -> m a
    -- runs an ExceptT, throwing its error, modified by func, in the inner
    --  monad
    """  #151 (line in Coconut source)
    from prelude.Control.Monad.Trans.Except import runExceptT  #152 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runExceptT(m), _coconut_partial(either, _coconut_base_compose(func, (throwError, 0, False)), pure))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyError)  #146 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def mapError(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #156 (line in Coconut source)
    """
    mapError :: (MonadError e m, MonadError e' n) => (m (Either e a) -> n (Either e' b)) -> m a -> n b
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(tryError(m)), liftEither)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapError)  #156 (line in Coconut source)


__all__ = [  #163 (line in Coconut source)
    "MonadError",  #164 (line in Coconut source)
    "ThrowError",  #165 (line in Coconut source)
    "throwError",  #166 (line in Coconut source)
    "catchError",  #167 (line in Coconut source)
    "handleError",  #168 (line in Coconut source)
    "liftEither",  #169 (line in Coconut source)
    "tryError",  #170 (line in Coconut source)
    "withError",  #171 (line in Coconut source)
    "mapError",  #172 (line in Coconut source)
    "onError",  #173 (line in Coconut source)
    "modifyError"]  #174 (line in Coconut source)
