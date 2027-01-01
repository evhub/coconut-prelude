#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4c367ea0

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Yesod/Core/Internal/Run.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Internal.Run: how handlers are run: with the site's middleware
around them, and with whatever they throw turned into pages by its
__errorHandler__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import ErrorCall  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Monad.Logger import LevelError  #22 (line in Coconut source)
from prelude.Control.Monad.Logger import LogFunc  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #23 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import withInternalState  #23 (line in Coconut source)
from prelude.Data.IORef import newIORef  #28 (line in Coconut source)
from prelude.Data.IORef import readIORef  #28 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #28 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #29 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #30 (line in Coconut source)
from prelude.Network.HTTP.Types import http11  #31 (line in Coconut source)
from prelude.Network.HTTP.Types import movedPermanently301  #31 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #31 (line in Coconut source)
from prelude.Network.HTTP.Types import status201  #31 (line in Coconut source)
from prelude.Network.HTTP.Types import status500  #31 (line in Coconut source)
from prelude.Network.Wai.Internal import Application  #38 (line in Coconut source)
from prelude.Network.Wai.Internal import KnownLength  #38 (line in Coconut source)
from prelude.Network.Wai.Internal import Request  #38 (line in Coconut source)
from prelude.Network.Wai.Internal import ResponseReceived  #38 (line in Coconut source)
from prelude.Network.Wai.Internal import defaultRequest  #38 (line in Coconut source)
from prelude.Yesod.Core.Class.Yesod import resolveApproot  #45 (line in Coconut source)
from prelude.Yesod.Core.Content import emptyContent  #46 (line in Coconut source)
from prelude.Yesod.Core.Content import toContent  #46 (line in Coconut source)
from prelude.Yesod.Core.Content import toTypedContent  #46 (line in Coconut source)
from prelude.Yesod.Core.Content import typePlain  #46 (line in Coconut source)
from prelude.Yesod.Core.Internal.Request import parseWaiRequest  #52 (line in Coconut source)
from prelude.Yesod.Core.Internal.Request import tooLargeResponse  #52 (line in Coconut source)
from prelude.Yesod.Core.Internal.Response import defaultStatus  #53 (line in Coconut source)
from prelude.Yesod.Core.Internal.Response import evaluateContent  #53 (line in Coconut source)
from prelude.Yesod.Core.Internal.Response import getStatus  #53 (line in Coconut source)
from prelude.Yesod.Core.Internal.Response import yarToResponse  #53 (line in Coconut source)
from prelude.Yesod.Core.Internal.Util import getCurrentMaxExpiresRFC1123  #59 (line in Coconut source)
from prelude.Yesod.Core.Types import deferred  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentFile  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import ErrorResponse  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import GHState  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerContents  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerData  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerException  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HCContent  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HCCreated  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HCError  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HCRedirect  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HCSendFile  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HCWai  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import HCWaiApp  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import Header  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import Header_  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import InternalError  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import Logger  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import RunHandlerEnv  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import SessionMap  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import TypedContent  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodApp  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodRequest  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodResponse  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodRunnerEnv  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import YRPlain  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import YRWai  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import YRWaiApp  #60 (line in Coconut source)
from prelude.Yesod.Core.Types import runHandlerFor  #60 (line in Coconut source)
from prelude.Yesod.Routes.Class import renderRoute  #92 (line in Coconut source)


if TYPE_CHECKING:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def toErrorHandler(exc: BaseException) -> ErrorResponse:  #95 (line in Coconut source)
        """
    toErrorHandler :: SomeException -> IO ErrorResponse
    """  #95 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, HandlerException, 'HandlerException', 0, ('contents',))  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, HCError, 'HCError', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        if _coconut.isinstance(exc, HandlerException) and _coconut.bool():  #100 (line in Coconut source)
            err = _coconut_sentinel  #100 (line in Coconut source)
            return err  #100 (line in Coconut source)
        _coconut_case_exc_0 = _coconut_sentinel  #101 (line in Coconut source)
        return errFromShow(_coconut_case_exc_0)  #101 (line in Coconut source)


else:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'BaseException', "return": 'ErrorResponse'})  #95 (line in Coconut source)
    def toErrorHandler(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
        """
    toErrorHandler :: SomeException -> IO ErrorResponse
    """  #95 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, HandlerException if TYPE_CHECKING or _coconut_type(HandlerException) is _coconut_type else _coconut_checkable(HandlerException)):  #100 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, HandlerException, 'HandlerException', 0, ('contents',))  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #100 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_0, 'contents', _coconut_sentinel)  #100 (line in Coconut source)
                        if (_coconut_match_temp_2 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_2, HCError if TYPE_CHECKING or _coconut_type(HCError) is _coconut_type else _coconut_checkable(HCError))):  #100 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, HCError, 'HCError', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #100 (line in Coconut source)
                                _coconut_match_set_name_err = _coconut_match_temp_3[0]  #100 (line in Coconut source)
                                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                    _coconut_match_check_0 = True  #100 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #100 (line in Coconut source)
                                _coconut_match_check_0 = None  #100 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, HCError, 'HCError', 1, ())  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #100 (line in Coconut source)
                        _coconut_match_check_0 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, HandlerException, 'HandlerException', 0, ('contents',))  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                err = _coconut_match_set_name_err  #100 (line in Coconut source)

                return err  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #101 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_4  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #101 (line in Coconut source)

                return _coconut_tail_call_of(errFromShow)(exc)  #101 (line in Coconut source)



        if not _coconut_match_check_0:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toErrorHandler', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #95 (line in Coconut source)




@_coconut_tco  #104 (line in Coconut source)
def errFromShow(exc: BaseException) -> ErrorResponse:  #104 (line in Coconut source)
    """
    errFromShow :: SomeException -> IO ErrorResponse
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(InternalError)(  #108 (line in Coconut source)
        str(exc) if (isinstance)(exc, ErrorCall) else f"{type(exc).__name__}: {exc}")  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errFromShow)  #104 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def _contents_of(exc: BaseException) -> HandlerContents:  #113 (line in Coconut source)
        """How a handler ended, if it threw something."""  #113 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, HandlerException, 'HandlerException', 0, ('contents',))  # type: _coconut_matched_fields  #116 (line in Coconut source)
        if _coconut.isinstance(exc, HandlerException):  #116 (line in Coconut source)
            contents = _coconut_sentinel  #116 (line in Coconut source)
            return contents  #116 (line in Coconut source)
        return HCError(toErrorHandler(exc))  #117 (line in Coconut source)


else:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'BaseException', "return": 'HandlerContents'})  #113 (line in Coconut source)
    def _contents_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
        """How a handler ended, if it threw something."""  #113 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, HandlerException if TYPE_CHECKING or _coconut_type(HandlerException) is _coconut_type else _coconut_checkable(HandlerException)):  #116 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, HandlerException, 'HandlerException', 0, ('contents',))  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #116 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_5, 'contents', _coconut_sentinel)  #116 (line in Coconut source)
                        if _coconut_match_temp_7 is not _coconut_sentinel:  #116 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_7  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_1 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #116 (line in Coconut source)
                        _coconut_match_check_1 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, HandlerException, 'HandlerException', 0, ('contents',))  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #116 (line in Coconut source)

                return contents  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #117 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_8  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #117 (line in Coconut source)

                return _coconut_tail_call_of(HCError)(toErrorHandler(exc))  #117 (line in Coconut source)



        if not _coconut_match_check_1:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _contents_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #113 (line in Coconut source)




@do  #120 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
async def basicRunHandler(  #121 (line in Coconut source)
    env: RunHandlerEnv,  #122 (line in Coconut source)
    handler: HandlerFor[T.Any, T.Any],  #123 (line in Coconut source)
    yreq: YesodRequest,  #124 (line in Coconut source)
    state: InternalState  #125 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[GHState, HandlerContents])]:  #126 (line in Coconut source)
    """
    basicRunHandler ::
        ToTypedContent c
        => RunHandlerEnv site site -> HandlerFor site c -> YesodRequest -> InternalState
        -> IO (GHState, HandlerContents)
    """  #132 (line in Coconut source)
    ref = await newIORef(GHState(yreq.reqSession))  #133 (line in Coconut source)
    contents = await env.rheCatchHandlerExceptions(  #134 (line in Coconut source)
        runHandlerFor(handler, HandlerData(yreq, env, ref, state)).__fmap__(  #135 (line in Coconut source)
            lambda x: HCContent(defaultStatus, toTypedContent(x))),  #136 (line in Coconut source)
        _coconut_base_compose(_contents_of, (IO.__pure__, 0, False)))  #138 (line in Coconut source)
    final = await readIORef(ref)  #140 (line in Coconut source)
    return IO.__pure__((final, contents))  #141 (line in Coconut source)



def runHandler(env: RunHandlerEnv, handler: HandlerFor[T.Any, T.Any]) -> YesodApp:  #144 (line in Coconut source)
    """
    runHandler :: ToTypedContent c => RunHandlerEnv site site -> HandlerFor site c -> YesodApp
    """  #147 (line in Coconut source)

    @do  #149 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"YesodRequest": lambda: not TYPE_CHECKING and YesodRequest, "InternalState": lambda: not TYPE_CHECKING and InternalState, "IO": lambda: not TYPE_CHECKING and IO, "YesodResponse": lambda: not TYPE_CHECKING and YesodResponse})  #150 (line in Coconut source)
    async def run(yreq: YesodRequest, state: InternalState) -> IO[YesodResponse]:  #150 (line in Coconut source)
        final, contents = await basicRunHandler(env, handler, yreq, state)  #151 (line in Coconut source)
        return handleContents(  #152 (line in Coconut source)
            _coconut_partial(handleError, env, yreq, state, final.ghsSession, final.ghsHeaders),  #153 (line in Coconut source)
            final.ghsSession,  #154 (line in Coconut source)
            final.ghsHeaders,  #155 (line in Coconut source)
            contents)  #156 (line in Coconut source)


    return run  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runHandler)  #144 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def handleError(  #162 (line in Coconut source)
    env: RunHandlerEnv,  #163 (line in Coconut source)
    yreq: YesodRequest,  #164 (line in Coconut source)
    state: InternalState,  #165 (line in Coconut source)
    session: SessionMap,  #166 (line in Coconut source)
    headers: _coconut.typing.Sequence[Header],  #167 (line in Coconut source)
    err: ErrorResponse  #168 (line in Coconut source)
    ) -> IO[YesodResponse]:  #169 (line in Coconut source)
    """
    handleError ::
        RunHandlerEnv sub site -> YesodRequest -> InternalState -> Map Text ByteString -> [Header]
        -> ErrorResponse -> IO YesodResponse
    """  #174 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _coconut_where_with_error_0(answer: YesodResponse) -> YesodResponse:  #178 (line in Coconut source)
        _coconut_case_match_to_0 = answer  #179 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #180 (line in Coconut source)
            _coconut_match_set_name_status = _coconut.unmatched  #180 (line in Coconut source)
            _coconut_match_set_name_more = _coconut.unmatched  #180 (line in Coconut source)
            status = _coconut.unmatched  #180 (line in Coconut source)
            more = _coconut.unmatched  #180 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, YRPlain if TYPE_CHECKING or _coconut_type(YRPlain) is _coconut_type else _coconut_checkable(YRPlain)):  #180 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, YRPlain, 'YRPlain', 5)  # type: _coconut_matched_fields  #180 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #180 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_9[0]  #180 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_match_temp_9[1]  #180 (line in Coconut source)
                _coconut_case_match_check_0 = True  #180 (line in Coconut source)
        if _coconut_case_match_check_0:  #180 (line in Coconut source)
            status = _coconut_match_set_name_status  #180 (line in Coconut source)
            more = _coconut_match_set_name_more  #180 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                assert _coconut.isinstance(answer, YRPlain)  #181 (line in Coconut source)
            return _coconut_tail_call_of(T.cast(  #180 (line in Coconut source)
                YRPlain, answer  #181 (line in Coconut source)
                )._replace)(  #182 (line in Coconut source)
                status=getStatus(err) if status == defaultStatus else status,  #183 (line in Coconut source)
                headers=[*headers, *more])  #184 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            other = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #186 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(YRPlain, 5)[0] or YRPlain)  #186 (line in Coconut source)
        other = _coconut_case_match_to_0  #186 (line in Coconut source)
        return other  #186 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_with_error_0, None, lambda: {"YesodResponse": lambda: YesodResponse})  #178 (line in Coconut source)


    return _coconut_tail_call_of(env.rheOnError(err)(yreq._replace(reqSession=session), state).__fmap__)(_coconut_where_with_error_0)  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleError)  #162 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _header(name: bytes, value: str) -> Header:  #189 (line in Coconut source)
    return _coconut_tail_call_of(Header_)(mk(name), value.encode())  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #189 (line in Coconut source)


_no_caching = [  #192 (line in Coconut source)
    _header(b"Cache-Control", "no-cache, must-revalidate"),  #193 (line in Coconut source)
    _header(b"Expires", "Thu, 01 Jan 1970 05:05:05 GMT")]  #194 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def handleContents(on_error: _coconut.typing.Callable[[ErrorResponse], IO[YesodResponse]], session: SessionMap, headers: _coconut.typing.Sequence[Header], contents: HandlerContents) -> IO[YesodResponse]:  #198 (line in Coconut source)
        """
    handleContents ::
        (ErrorResponse -> IO YesodResponse) -> Map Text ByteString -> [Header] -> HandlerContents
        -> IO YesodResponse
    """  #198 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #198 (line in Coconut source)
            if _coconut.isinstance(contents, _coconut.unhandled_data_type(HCError, 1)[0] or HCError) or _coconut.isinstance(contents, _coconut.unhandled_data_type(HCRedirect, 2)[0] or HCRedirect) or _coconut.isinstance(contents, _coconut.unhandled_data_type(HCSendFile, 3)[0] or HCSendFile) or _coconut.isinstance(contents, _coconut.unhandled_data_type(HCCreated, 1)[0] or HCCreated) or _coconut.isinstance(contents, _coconut.unhandled_data_type(HCWai, 1)[0] or HCWai) or _coconut.isinstance(contents, _coconut.unhandled_data_type(HCWaiApp, 1)[0] or HCWaiApp):  #198 (line in Coconut source)
                pass  #198 (line in Coconut source)
            elif _coconut.isinstance(contents, _coconut.unhandled_data_type(HCContent, 2)[0] or HCContent):  #198 (line in Coconut source)
                _coconut.match_unhandled(contents)  #198 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(HCContent)(contents))[1]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(TypedContent, 2)[0] or TypedContent):  #198 (line in Coconut source)
                    pass  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #198 (line in Coconut source)
            else:  #198 (line in Coconut source)
                _coconut.match_must_be_total(contents)  #198 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, HCContent, 'HCContent', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TypedContent, 'TypedContent', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, HCError, 'HCError', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, HCRedirect, 'HCRedirect', 2)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, HCSendFile, 'HCSendFile', 3)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, HCCreated, 'HCCreated', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, HCWai, 'HCWai', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, HCWaiApp, 'HCWaiApp', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        if _coconut.isinstance(contents, HCContent) and _coconut.bool():  #210 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(HCContent)(contents))[1]  #210 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, TypedContent)  #210 (line in Coconut source)
            _coconut_case_status_0 = _coconut.data_fields_tuple(_coconut.fields_of(HCContent)(contents))[0]  #210 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypedContent)(_coconut_case_item_0))[0]  #210 (line in Coconut source)
            content = _coconut.data_fields_tuple(_coconut.fields_of(TypedContent)(_coconut_case_item_0))[1]  #210 (line in Coconut source)
            return evaluateContent(content).__bind__(  #211 (line in Coconut source)
                lambda made: (  #212 (line in Coconut source)
                    on_error(made.x)  #213 (line in Coconut source)
                    if (isinstance)(made, Left)  #214 (line in Coconut source)
                    else IO.__pure__(YRPlain(_coconut_case_status_0, headers, _coconut_case_tp_0, made.x, session))))  #215 (line in Coconut source)
        if _coconut.isinstance(contents, HCError):  #218 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(HCError)(contents))[0]  #218 (line in Coconut source)
            return on_error(err)  #218 (line in Coconut source)
        if _coconut.isinstance(contents, HCRedirect):  #219 (line in Coconut source)
            _coconut_case_url_0 = _coconut_sentinel  #219 (line in Coconut source)
            _coconut_case_status_1 = _coconut.data_fields_tuple(_coconut.fields_of(HCRedirect)(contents))[0]  #219 (line in Coconut source)
            return IO.__pure__(  #219 (line in Coconut source)
                YRPlain(_coconut_case_status_1, [*([] if  #220 (line in Coconut source)
                        _coconut_case_status_1 == movedPermanently301 else _no_caching),  #223 (line in Coconut source)
                        _header(b"Location", _coconut_case_url_0),  #224 (line in Coconut source)
                        *headers],  #225 (line in Coconut source)
                    typePlain,  #227 (line in Coconut source)
                    emptyContent,  #228 (line in Coconut source)
                    session))  #229 (line in Coconut source)
        if _coconut.isinstance(contents, HCSendFile):  #232 (line in Coconut source)
            path = _coconut_sentinel  #232 (line in Coconut source)
            _coconut_case_tp_1 = _coconut.data_fields_tuple(_coconut.fields_of(HCSendFile)(contents))[0]  #232 (line in Coconut source)
            part = _coconut.data_fields_tuple(_coconut.fields_of(HCSendFile)(contents))[2]  #232 (line in Coconut source)
            return IO.__pure__(YRPlain(status200, headers, _coconut_case_tp_1, ContentFile(path, part), session))  #233 (line in Coconut source)
        if _coconut.isinstance(contents, HCCreated):  #234 (line in Coconut source)
            _coconut_case_url_1 = _coconut.data_fields_tuple(_coconut.fields_of(HCCreated)(contents))[0]  #234 (line in Coconut source)
            return IO.__pure__(  #234 (line in Coconut source)
                YRPlain(  #235 (line in Coconut source)
                    status201,  #236 (line in Coconut source)
                    [_header(b"Location", _coconut_case_url_1), *headers],  #237 (line in Coconut source)
                    typePlain,  #238 (line in Coconut source)
                    emptyContent,  #239 (line in Coconut source)
                    session))  #240 (line in Coconut source)
        if _coconut.isinstance(contents, HCWai):  #243 (line in Coconut source)
            response = _coconut.data_fields_tuple(_coconut.fields_of(HCWai)(contents))[0]  #243 (line in Coconut source)
            return IO.__pure__(YRWai(response))  #243 (line in Coconut source)
        if _coconut.isinstance(contents, HCWaiApp):  #244 (line in Coconut source)
            app = _coconut.data_fields_tuple(_coconut.fields_of(HCWaiApp)(contents))[0]  #244 (line in Coconut source)
            return IO.__pure__(YRWaiApp(app))  #244 (line in Coconut source)


        raise _coconut.NotImplementedError  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('4 on_error, session, headers, contents', {"on_error": '_coconut.typing.Callable[[ErrorResponse], IO[YesodResponse]]', "session": 'SessionMap', "headers": '_coconut.typing.Sequence[Header]', "contents": 'HandlerContents', "return": 'IO[YesodResponse]'})  #198 (line in Coconut source)
    def handleContents(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """
    handleContents ::
        (ErrorResponse -> IO YesodResponse) -> Map Text ByteString -> [Header] -> HandlerContents
        -> IO YesodResponse
    """  #198 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        if not _coconut_match_check_2:  #210 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_error" not in _coconut_match_kwargs) and ("session" not in _coconut_match_kwargs) and ("headers" not in _coconut_match_kwargs):  #210 (line in Coconut source)
                _coconut_match_set_name_on_error = _coconut_match_args[0]  #210 (line in Coconut source)
                _coconut_match_set_name_session = _coconut_match_args[1]  #210 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_match_args[2]  #210 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, HCContent if TYPE_CHECKING or _coconut_type(HCContent) is _coconut_type else _coconut_checkable(HCContent)):  #210 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, HCContent, 'HCContent', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_11[0]  #210 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[1]  #210 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, TypedContent if TYPE_CHECKING or _coconut_type(TypedContent) is _coconut_type else _coconut_checkable(TypedContent)):  #210 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, TypedContent, 'TypedContent', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #210 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_13[0]  #210 (line in Coconut source)
                                _coconut_match_set_name_content = _coconut_match_temp_13[1]  #210 (line in Coconut source)
                                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                                    _coconut_match_check_2 = True  #210 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #210 (line in Coconut source)
                                _coconut_match_check_2 = None  #210 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_12, TypedContent, 'TypedContent', 2, ())  #210 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #210 (line in Coconut source)
                        _coconut_match_check_2 = None  #210 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_10, HCContent, 'HCContent', 2, ())  #210 (line in Coconut source)
            if _coconut_match_check_2:  #210 (line in Coconut source)
                on_error = _coconut_match_set_name_on_error  #210 (line in Coconut source)
                session = _coconut_match_set_name_session  #210 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #210 (line in Coconut source)
                status = _coconut_match_set_name_status  #210 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #210 (line in Coconut source)
                content = _coconut_match_set_name_content  #210 (line in Coconut source)

                return _coconut_tail_call_of(evaluateContent(content).__bind__)(  #211 (line in Coconut source)
                    lambda made: (  #212 (line in Coconut source)
                        on_error(made.x)  #213 (line in Coconut source)
                        if (isinstance)(made, Left)  #214 (line in Coconut source)
                        else IO.__pure__(YRPlain(status, headers, tp, made.x, session))))  #215 (line in Coconut source)

        if not _coconut_match_check_2:  #218 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_error" not in _coconut_match_kwargs):  #218 (line in Coconut source)
                _coconut_match_set_name_on_error = _coconut_match_args[0]  #218 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3]  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, HCError if TYPE_CHECKING or _coconut_type(HCError) is _coconut_type else _coconut_checkable(HCError)):  #218 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, HCError, 'HCError', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #218 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_15[0]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_2 = True  #218 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #218 (line in Coconut source)
                        _coconut_match_check_2 = None  #218 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_14, HCError, 'HCError', 1, ())  #218 (line in Coconut source)
            if _coconut_match_check_2:  #218 (line in Coconut source)
                on_error = _coconut_match_set_name_on_error  #218 (line in Coconut source)
                err = _coconut_match_set_name_err  #218 (line in Coconut source)

                return _coconut_tail_call_of(on_error)(err)  #218 (line in Coconut source)

        if not _coconut_match_check_2:  #219 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("session" not in _coconut_match_kwargs) and ("headers" not in _coconut_match_kwargs):  #219 (line in Coconut source)
                _coconut_match_set_name_session = _coconut_match_args[1]  #219 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_match_args[2]  #219 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3]  #219 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, HCRedirect if TYPE_CHECKING or _coconut_type(HCRedirect) is _coconut_type else _coconut_checkable(HCRedirect)):  #219 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, HCRedirect, 'HCRedirect', 2)  # type: _coconut_matched_fields  #219 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #219 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_17[0]  #219 (line in Coconut source)
                        _coconut_match_set_name_url = _coconut_match_temp_17[1]  #219 (line in Coconut source)
                        if not _coconut_match_kwargs:  #219 (line in Coconut source)
                            _coconut_match_check_2 = True  #219 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #219 (line in Coconut source)
                        _coconut_match_check_2 = None  #219 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, HCRedirect, 'HCRedirect', 2, ())  #219 (line in Coconut source)
            if _coconut_match_check_2:  #219 (line in Coconut source)
                session = _coconut_match_set_name_session  #219 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #219 (line in Coconut source)
                status = _coconut_match_set_name_status  #219 (line in Coconut source)
                url = _coconut_match_set_name_url  #219 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #219 (line in Coconut source)
                    YRPlain(  #220 (line in Coconut source)
                        status, [  #221 (line in Coconut source)
                            *([] if status == movedPermanently301 else _no_caching),  #223 (line in Coconut source)
                            _header(b"Location", url),  #224 (line in Coconut source)
                            *headers],  #225 (line in Coconut source)
                        typePlain,  #227 (line in Coconut source)
                        emptyContent,  #228 (line in Coconut source)
                        session))  #229 (line in Coconut source)

        if not _coconut_match_check_2:  #232 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("session" not in _coconut_match_kwargs) and ("headers" not in _coconut_match_kwargs):  #232 (line in Coconut source)
                _coconut_match_set_name_session = _coconut_match_args[1]  #232 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_match_args[2]  #232 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, HCSendFile if TYPE_CHECKING or _coconut_type(HCSendFile) is _coconut_type else _coconut_checkable(HCSendFile)):  #232 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, HCSendFile, 'HCSendFile', 3)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_19[0]  #232 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_19[1]  #232 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_19[2]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_2 = True  #232 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #232 (line in Coconut source)
                        _coconut_match_check_2 = None  #232 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, HCSendFile, 'HCSendFile', 3, ())  #232 (line in Coconut source)
            if _coconut_match_check_2:  #232 (line in Coconut source)
                session = _coconut_match_set_name_session  #232 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #232 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #232 (line in Coconut source)
                path = _coconut_match_set_name_path  #232 (line in Coconut source)
                part = _coconut_match_set_name_part  #232 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(YRPlain(status200, headers, tp, ContentFile(path, part), session))  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #234 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("session" not in _coconut_match_kwargs) and ("headers" not in _coconut_match_kwargs):  #234 (line in Coconut source)
                _coconut_match_set_name_session = _coconut_match_args[1]  #234 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_match_args[2]  #234 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[3]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, HCCreated if TYPE_CHECKING or _coconut_type(HCCreated) is _coconut_type else _coconut_checkable(HCCreated)):  #234 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, HCCreated, 'HCCreated', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_url = _coconut_match_temp_21[0]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_2 = True  #234 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #234 (line in Coconut source)
                        _coconut_match_check_2 = None  #234 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_20, HCCreated, 'HCCreated', 1, ())  #234 (line in Coconut source)
            if _coconut_match_check_2:  #234 (line in Coconut source)
                session = _coconut_match_set_name_session  #234 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #234 (line in Coconut source)
                url = _coconut_match_set_name_url  #234 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #234 (line in Coconut source)
                    YRPlain(  #235 (line in Coconut source)
                        status201,  #236 (line in Coconut source)
                        [_header(b"Location", url), *headers],  #237 (line in Coconut source)
                        typePlain,  #238 (line in Coconut source)
                        emptyContent,  #239 (line in Coconut source)
                        session))  #240 (line in Coconut source)

        if not _coconut_match_check_2:  #243 (line in Coconut source)
            if _coconut_match_args_len == 4:  #243 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, HCWai if TYPE_CHECKING or _coconut_type(HCWai) is _coconut_type else _coconut_checkable(HCWai)):  #243 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, HCWai, 'HCWai', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #243 (line in Coconut source)
                        _coconut_match_set_name_response = _coconut_match_temp_23[0]  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_2 = True  #243 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #243 (line in Coconut source)
                        _coconut_match_check_2 = None  #243 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_22, HCWai, 'HCWai', 1, ())  #243 (line in Coconut source)
            if _coconut_match_check_2:  #243 (line in Coconut source)
                response = _coconut_match_set_name_response  #243 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(YRWai(response))  #243 (line in Coconut source)

        if not _coconut_match_check_2:  #244 (line in Coconut source)
            if _coconut_match_args_len == 4:  #244 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, HCWaiApp if TYPE_CHECKING or _coconut_type(HCWaiApp) is _coconut_type else _coconut_checkable(HCWaiApp)):  #244 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, HCWaiApp, 'HCWaiApp', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #244 (line in Coconut source)
                        _coconut_match_set_name_app = _coconut_match_temp_25[0]  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_2 = True  #244 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #244 (line in Coconut source)
                        _coconut_match_check_2 = None  #244 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_24, HCWaiApp, 'HCWaiApp', 1, ())  #244 (line in Coconut source)
            if _coconut_match_check_2:  #244 (line in Coconut source)
                app = _coconut_match_set_name_app  #244 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(YRWaiApp(app))  #244 (line in Coconut source)



        if not _coconut_match_check_2:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def handleContents', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #198 (line in Coconut source)




def safeEh(log: LogFunc, err: ErrorResponse) -> YesodApp:  #247 (line in Coconut source)
    """
    safeEh :: (Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> ErrorResponse -> YesodApp
    -- for errors while making the page for an error
    """  #251 (line in Coconut source)
    return lambda yreq, _: log(  #252 (line in Coconut source)
        SrcLoc("", "", 0),  #253 (line in Coconut source)
        "yesod-core",  #254 (line in Coconut source)
        LevelError(),  #255 (line in Coconut source)
        f"Error handler errored out: {err!r}"  #256 (line in Coconut source)
        ).__fmap__(const(  #257 (line in Coconut source)
        YRPlain(  #258 (line in Coconut source)
            status500, [],  #259 (line in Coconut source)
            typePlain,  #261 (line in Coconut source)
            toContent(b"Internal Server Error"),  #262 (line in Coconut source)
            yreq.reqSession)))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeEh)  #247 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def _env_for(  #268 (line in Coconut source)
    site: T.Any,  #269 (line in Coconut source)
    root: str,  #270 (line in Coconut source)
    route: Maybe[T.Any],  #271 (line in Coconut source)
    log: LogFunc,  #272 (line in Coconut source)
    max_expires: str,  #273 (line in Coconut source)
    on_error: _coconut.typing.Callable[[ErrorResponse], YesodApp]  #274 (line in Coconut source)
    ) -> RunHandlerEnv:  #275 (line in Coconut source)
    return _coconut_tail_call_of(RunHandlerEnv)(  #276 (line in Coconut source)
        rheRender=_coconut_partial(yesodRender, site, root),  #277 (line in Coconut source)
        rheRoute=route,  #278 (line in Coconut source)
        rheRouteToMaster=ident,  #279 (line in Coconut source)
        rheSite=site,  #280 (line in Coconut source)
        rheChild=site,  #281 (line in Coconut source)
        rheUpload=site.__fileUpload__,  #282 (line in Coconut source)
        rheLog=log,  #283 (line in Coconut source)
        rheOnError=on_error,  #284 (line in Coconut source)
        rheMaxExpires=max_expires,  #285 (line in Coconut source)
        rheCatchHandlerExceptions=site.__catchHandlerExceptions__)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_env_for)  #268 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #291 (line in Coconut source)

@do  #290 (line in Coconut source)
@_coconut_lazy_annotated  #291 (line in Coconut source)
async def runFakeHandler(  #291 (line in Coconut source)
    session: SessionMap,  #292 (line in Coconut source)
    logger: _coconut.typing.Callable[[T.Any], Logger],  #293 (line in Coconut source)
    site: T.Any,  #294 (line in Coconut source)
    handler: HandlerFor[T.Any, _coconut_typevar_A_0]  #295 (line in Coconut source)
    ) -> IO[Either[ErrorResponse, _coconut_typevar_A_0]]:  #296 (line in Coconut source)
    """
    runFakeHandler ::
        (Yesod site, MonadIO m)
        => SessionMap -> (site -> Logger) -> site -> HandlerFor site a -> m (Either ErrorResponse a)
    -- runs a handler without a request, such as at a site's start
    """  #302 (line in Coconut source)
    max_expires = await getCurrentMaxExpiresRFC1123  #303 (line in Coconut source)
    result = await newIORef(  #304 (line in Coconut source)
        T.cast(  #305 (line in Coconut source)
            T.Any, Left(InternalError("runFakeHandler: no result"))))  #306 (line in Coconut source)
    req = defaultRequest._replace(  #309 (line in Coconut source)
        requestMethod=b"POST",  #310 (line in Coconut source)
        httpVersion=http11,  #311 (line in Coconut source)
        rawPathInfo=b"/runFakeHandler/pathInfo",  #312 (line in Coconut source)
        pathInfo=["runFakeHandler", "pathInfo"])  #313 (line in Coconut source)
    env = _env_for(  #315 (line in Coconut source)
        site,  #316 (line in Coconut source)
        resolveApproot(site, req),  #317 (line in Coconut source)
        nothing,  #318 (line in Coconut source)
        site.__messageLoggerSource__(logger(site)),  #319 (line in Coconut source)
        max_expires,  #320 (line in Coconut source)
        lambda err: lambda yreq, _: writeIORef(result, Left(err)).__fmap__(const(  #321 (line in Coconut source)
            YRPlain(  #322 (line in Coconut source)
                status500, [],  #323 (line in Coconut source)
                typePlain,  #325 (line in Coconut source)
                toContent(b"runFakeHandler: errHandler"),  #326 (line in Coconut source)
                yreq.reqSession))))  #327 (line in Coconut source)
    await runResourceT(  #331 (line in Coconut source)
        withInternalState(lambda state: liftIO(  #332 (line in Coconut source)
            runHandler(  #333 (line in Coconut source)
                env,  #334 (line in Coconut source)
                HandlerFor.resolve(handler).__bind__(  #335 (line in Coconut source)
                    lambda x: liftIO(writeIORef(result, Right(x))))  #336 (line in Coconut source)
            )(  #338 (line in Coconut source)
                YesodRequest([], [], req, [], Just("NaN"), session, []), state))))  #339 (line in Coconut source)
    return readIORef(result)  #343 (line in Coconut source)



def yesodRunner(  #346 (line in Coconut source)
    handler: HandlerFor[T.Any, T.Any],  #347 (line in Coconut source)
    env: YesodRunnerEnv,  #348 (line in Coconut source)
    route: Maybe[T.Any]  #349 (line in Coconut source)
    ) -> Application:  #350 (line in Coconut source)
    """
    yesodRunner ::
        (ToTypedContent res, Yesod site)
        => HandlerFor site res -> YesodRunnerEnv site -> Maybe (Route site) -> Application
    """  #355 (line in Coconut source)

    @do  #357 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Request": lambda: not TYPE_CHECKING and  #358 (line in Coconut source)
        Request, "T": lambda: not TYPE_CHECKING and  #359 (line in Coconut source)
        T, "IO": lambda: not TYPE_CHECKING and  #360 (line in Coconut source)
        IO, "ResponseReceived": lambda: not TYPE_CHECKING and ResponseReceived})  #361 (line in Coconut source)
    async def run(  #358 (line in Coconut source)
        req: Request,  #359 (line in Coconut source)
        respond: T.Any  #360 (line in Coconut source)
        ) -> IO[ResponseReceived]:  #361 (line in Coconut source)
        most = await env.yreSite.__maximumContentLengthIO__(route)  #362 (line in Coconut source)
        size = req.requestBodyLength  #363 (line in Coconut source)
        return (  #364 (line in Coconut source)
            respond(tooLargeResponse(most.x, size.size))  #365 (line in Coconut source)
            if (isinstance)(size, KnownLength) and  #366 (line in Coconut source)
            (isinstance)(most, Just)  #367 (line in Coconut source)
            and most.x < size.size  #368 (line in Coconut source)
            else _run_request(handler, env, route, most, req, respond))  #369 (line in Coconut source)


    return T.cast(T.Any, run)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yesodRunner)  #346 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def _not_saved(_session: SessionMap) -> IO[_coconut.typing.Sequence[Header]]:  #375 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)([])  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_saved)  #375 (line in Coconut source)


@do  #378 (line in Coconut source)
@_coconut_lazy_annotated  #379 (line in Coconut source)
async def _run_request(  #379 (line in Coconut source)
    handler: HandlerFor[T.Any, T.Any],  #380 (line in Coconut source)
    env: YesodRunnerEnv,  #381 (line in Coconut source)
    route: Maybe[T.Any],  #382 (line in Coconut source)
    most: Maybe[int],  #383 (line in Coconut source)
    req: Request,  #384 (line in Coconut source)
    respond: T.Any  #385 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #386 (line in Coconut source)
    site = env.yreSite  #387 (line in Coconut source)
    session, save = await maybe(  #388 (line in Coconut source)
        IO.__pure__((_coconut_frozendict(), _not_saved)),  #389 (line in Coconut source)
        lambda backend: backend.sbLoadSession(req),  #390 (line in Coconut source)
        env.yreSessionBackend)  #391 (line in Coconut source)
    max_expires = await env.yreGetMaxExpires  #393 (line in Coconut source)
    yreq = await parseWaiRequest(  #394 (line in Coconut source)
        req, session, (isinstance)(env.yreSessionBackend, Just), most)  #395 (line in Coconut source)
    log = site.__messageLoggerSource__(env.yreLogger)  #397 (line in Coconut source)
    safe = _env_for(  #398 (line in Coconut source)
        site, resolveApproot(site, req), route, log, max_expires, _coconut_partial(safeEh, log))  #399 (line in Coconut source)
    full = safe._replace(  #401 (line in Coconut source)
        rheOnError=lambda err: runHandler(  #402 (line in Coconut source)
            safe, deferred(lambda: site.__errorHandler__(err))))  #403 (line in Coconut source)
    return site.__yesodWithInternalState__(  #406 (line in Coconut source)
        route,  #407 (line in Coconut source)
        lambda state: runHandler(full, site.__yesodMiddleware__(handler))(  #408 (line in Coconut source)
            yreq, state  #409 (line in Coconut source)
        ).__bind__(lambda answer: yarToResponse(answer, save, yreq, req, state, respond)))  #410 (line in Coconut source)



@_coconut_tco  #414 (line in Coconut source)
def yesodRender(  #414 (line in Coconut source)
    site: T.Any,  #415 (line in Coconut source)
    root: str,  #416 (line in Coconut source)
    route: T.Any,  #417 (line in Coconut source)
    query: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]=()  #418 (line in Coconut source)
    ) -> str:  #419 (line in Coconut source)
    """
    yesodRender :: Yesod y => y -> ResolvedApproot -> Route y -> [(Text, Text)] -> Text
    """  #422 (line in Coconut source)
    _coconut_where_pieces_0, _coconut_where_its_query_0 = renderRoute(route)  #428 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(  #423 (line in Coconut source)
        site.__joinPath__(root, _coconut_where_pieces_0, [*query, *_coconut_where_its_query_0]),  #424 (line in Coconut source)
        ident,  #425 (line in Coconut source)
        site.__urlParamRenderOverride__(route, query))  #426 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(yesodRender)  #414 (line in Coconut source)


__all__ = [  #431 (line in Coconut source)
    "basicRunHandler",  #432 (line in Coconut source)
    "errFromShow",  #433 (line in Coconut source)
    "handleContents",  #434 (line in Coconut source)
    "handleError",  #435 (line in Coconut source)
    "runFakeHandler",  #436 (line in Coconut source)
    "runHandler",  #437 (line in Coconut source)
    "safeEh",  #438 (line in Coconut source)
    "toErrorHandler",  #439 (line in Coconut source)
    "yesodRender",  #440 (line in Coconut source)
    "yesodRunner"]  #441 (line in Coconut source)
