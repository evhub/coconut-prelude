#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff89fd69

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Yesod/Core/Internal/Response.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Internal.Response: from what a handler gave to what's sent.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



from prelude.base.classes import liftIO  #5 (line in Coconut source)
from prelude.base.io import IO  #6 (line in Coconut source)
from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.types import maybe  #7 (line in Coconut source)
from prelude.Control.Exception.Safe import catchAny  #8 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runInternalState  #9 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #10 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #10 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #11 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #11 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #12 (line in Coconut source)
from prelude.Data.Conduit import Flush_  #13 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #13 (line in Coconut source)
import prelude.Data.Conduit.Combinators as _C  #14 (line in Coconut source)
from prelude.Network.HTTP.Types import Status  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import hContentLength  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import hContentType  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import mkStatus  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import status400  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import status401  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import status403  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import status404  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import status405  #15 (line in Coconut source)
from prelude.Network.HTTP.Types import status500  #15 (line in Coconut source)
from prelude.Network.Wai.Internal import Request  #28 (line in Coconut source)
from prelude.Network.Wai.Internal import Response  #28 (line in Coconut source)
from prelude.Network.Wai.Internal import ResponseReceived  #28 (line in Coconut source)
from prelude.Network.Wai.Internal import responseBuilder  #28 (line in Coconut source)
from prelude.Network.Wai.Internal import responseFile  #28 (line in Coconut source)
from prelude.Network.Wai.Internal import responseStream  #28 (line in Coconut source)
from prelude.Web.Cookie import renderSetCookieBS  #36 (line in Coconut source)
from prelude.Yesod.Core.Handler import tokenKey  #37 (line in Coconut source)
from prelude.Yesod.Core.Types import AddCookie  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import BadMethod  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import Content  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentBuilder  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentDontEvaluate  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentFile  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentSource  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import DeleteCookie  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import ErrorResponse  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import Header  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import Header_  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import InternalError  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import InvalidArgs  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import NotAuthenticated  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import NotFound  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import PermissionDenied  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import SaveSession  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodRequest  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import YesodResponse  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import YRPlain  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import YRWai  #38 (line in Coconut source)
from prelude.Yesod.Core.Types import YRWaiApp  #38 (line in Coconut source)


#: defaultStatus :: Status
#: -- of a handler that doesn't say what its status is
defaultStatus: Status = mkStatus(-1, b"INVALID DEFAULT STATUS")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


_set_cookie = mk(b"Set-Cookie")  #69 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    def headerToPair(header: Header) -> (_coconut.typing.Tuple[CI[bytes], bytes]):  #72 (line in Coconut source)
        """
    headerToPair :: Header -> (CI ByteString, ByteString)
    """  #72 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #72 (line in Coconut source)
            if _coconut.isinstance(header, _coconut.unhandled_data_type(AddCookie, 1)[0] or AddCookie) or _coconut.isinstance(header, _coconut.unhandled_data_type(DeleteCookie, 2)[0] or DeleteCookie) or _coconut.isinstance(header, _coconut.unhandled_data_type(Header_, 2)[0] or Header_):  #72 (line in Coconut source)
                pass  #72 (line in Coconut source)
            else:  #72 (line in Coconut source)
                _coconut.match_must_be_total(header)  #72 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, AddCookie, 'AddCookie', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, DeleteCookie, 'DeleteCookie', 2)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Header_, 'Header_', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        if _coconut.isinstance(header, AddCookie):  #77 (line in Coconut source)
            cookie = _coconut.data_fields_tuple(_coconut.fields_of(AddCookie)(header))[0]  #77 (line in Coconut source)
            return (_set_cookie, renderSetCookieBS(cookie))  #77 (line in Coconut source)
        if _coconut.isinstance(header, DeleteCookie):  #78 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(DeleteCookie)(header))[0]  #78 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(DeleteCookie)(header))[1]  #78 (line in Coconut source)
            return (_set_cookie,  #79 (line in Coconut source)
                _coconut_case_name_0 + b"=; path=" + path + b"; expires=Thu, 01-Jan-1970 00:00:00 GMT")  #80 (line in Coconut source)
        if _coconut.isinstance(header, Header_):  #82 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(Header_)(header))[0]  #82 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(Header_)(header))[1]  #82 (line in Coconut source)
            return (_coconut_case_name_1, value)  #82 (line in Coconut source)


        raise _coconut.NotImplementedError  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    @_coconut_match_params('1 header', {"header": 'Header', "return": '(_coconut.typing.Tuple[CI[bytes], bytes])'})  #72 (line in Coconut source)
    def headerToPair(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """
    headerToPair :: Header -> (CI ByteString, ByteString)
    """  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, AddCookie if TYPE_CHECKING or _coconut_type(AddCookie) is _coconut_type else _coconut_checkable(AddCookie)):  #77 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, AddCookie, 'AddCookie', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_cookie = _coconut_match_temp_1[0]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #77 (line in Coconut source)
                        _coconut_match_check_0 = None  #77 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, AddCookie, 'AddCookie', 1, ())  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                cookie = _coconut_match_set_name_cookie  #77 (line in Coconut source)

                return (_set_cookie, renderSetCookieBS(cookie))  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, DeleteCookie if TYPE_CHECKING or _coconut_type(DeleteCookie) is _coconut_type else _coconut_checkable(DeleteCookie)):  #78 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, DeleteCookie, 'DeleteCookie', 2)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #78 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_3[1]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #78 (line in Coconut source)
                        _coconut_match_check_0 = None  #78 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, DeleteCookie, 'DeleteCookie', 2, ())  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                name = _coconut_match_set_name_name  #78 (line in Coconut source)
                path = _coconut_match_set_name_path  #78 (line in Coconut source)

                return (_set_cookie,  #79 (line in Coconut source)
                    name + b"=; path=" + path + b"; expires=Thu, 01-Jan-1970 00:00:00 GMT")  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Header_ if TYPE_CHECKING or _coconut_type(Header_) is _coconut_type else _coconut_checkable(Header_)):  #82 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Header_, 'Header_', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_5[1]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #82 (line in Coconut source)
                        _coconut_match_check_0 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Header_, 'Header_', 2, ())  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                name = _coconut_match_set_name_name  #82 (line in Coconut source)
                value = _coconut_match_set_name_value  #82 (line in Coconut source)

                return (name, value)  #82 (line in Coconut source)



        if not _coconut_match_check_0:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def headerToPair', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #72 (line in Coconut source)




if TYPE_CHECKING:  #85 (line in Coconut source)
    def getStatus(err: ErrorResponse) -> Status:  #85 (line in Coconut source)
        """
    getStatus :: ErrorResponse -> Status
    """  #85 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #85 (line in Coconut source)
            if _coconut.isinstance(err, _coconut.unhandled_data_type(NotFound, 0)[0] or NotFound) or _coconut.isinstance(err, _coconut.unhandled_data_type(InternalError, 1)[0] or InternalError) or _coconut.isinstance(err, _coconut.unhandled_data_type(InvalidArgs, 1)[0] or InvalidArgs) or _coconut.isinstance(err, _coconut.unhandled_data_type(NotAuthenticated, 0)[0] or NotAuthenticated) or _coconut.isinstance(err, _coconut.unhandled_data_type(PermissionDenied, 1)[0] or PermissionDenied) or _coconut.isinstance(err, _coconut.unhandled_data_type(BadMethod, 1)[0] or BadMethod):  #85 (line in Coconut source)
                pass  #85 (line in Coconut source)
            else:  #85 (line in Coconut source)
                _coconut.match_must_be_total(err)  #85 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, NotFound, 'NotFound', 0)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, InternalError, 'InternalError', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, InvalidArgs, 'InvalidArgs', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, NotAuthenticated, 'NotAuthenticated', 0)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, PermissionDenied, 'PermissionDenied', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, BadMethod, 'BadMethod', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NotFound, _coconut.typing.cast(NotFound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #90 (line in Coconut source)
        if _coconut.is_instance(err, _coconut_case_instance_0):  #90 (line in Coconut source)
            return status404  #90 (line in Coconut source)
        if _coconut.isinstance(err, InternalError):  #91 (line in Coconut source)
            return status500  #91 (line in Coconut source)
        if _coconut.isinstance(err, InvalidArgs):  #92 (line in Coconut source)
            return status400  #92 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(NotAuthenticated, _coconut.typing.cast(NotAuthenticated, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #93 (line in Coconut source)
        if _coconut.is_instance(err, _coconut_case_instance_1):  #93 (line in Coconut source)
            return status401  #93 (line in Coconut source)
        if _coconut.isinstance(err, PermissionDenied):  #94 (line in Coconut source)
            return status403  #94 (line in Coconut source)
        if _coconut.isinstance(err, BadMethod):  #95 (line in Coconut source)
            return status405  #95 (line in Coconut source)


        raise _coconut.NotImplementedError  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_match_params('1 err', {"err": 'ErrorResponse', "return": 'Status'})  #85 (line in Coconut source)
    def getStatus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    getStatus :: ErrorResponse -> Status
    """  #85 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not _coconut_match_check_1:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, NotFound if TYPE_CHECKING or _coconut_type(NotFound) is _coconut_type else _coconut_checkable(NotFound)):  #90 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, NotFound, 'NotFound', 0)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_1 = True  #90 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #90 (line in Coconut source)
                        _coconut_match_check_1 = None  #90 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, NotFound, 'NotFound', 0, ())  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)

                return status404  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, InternalError if TYPE_CHECKING or _coconut_type(InternalError) is _coconut_type else _coconut_checkable(InternalError)):  #91 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, InternalError, 'InternalError', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_1 = True  #91 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #91 (line in Coconut source)
                        _coconut_match_check_1 = None  #91 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, InternalError, 'InternalError', 1, ())  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)

                return status500  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, InvalidArgs if TYPE_CHECKING or _coconut_type(InvalidArgs) is _coconut_type else _coconut_checkable(InvalidArgs)):  #92 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, InvalidArgs, 'InvalidArgs', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_1 = True  #92 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #92 (line in Coconut source)
                        _coconut_match_check_1 = None  #92 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, InvalidArgs, 'InvalidArgs', 1, ())  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)

                return status400  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, NotAuthenticated if TYPE_CHECKING or _coconut_type(NotAuthenticated) is _coconut_type else _coconut_checkable(NotAuthenticated)):  #93 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, NotAuthenticated, 'NotAuthenticated', 0)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_1 = True  #93 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #93 (line in Coconut source)
                        _coconut_match_check_1 = None  #93 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, NotAuthenticated, 'NotAuthenticated', 0, ())  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)

                return status401  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, PermissionDenied if TYPE_CHECKING or _coconut_type(PermissionDenied) is _coconut_type else _coconut_checkable(PermissionDenied)):  #94 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, PermissionDenied, 'PermissionDenied', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_1 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #94 (line in Coconut source)
                        _coconut_match_check_1 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, PermissionDenied, 'PermissionDenied', 1, ())  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)

                return status403  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, BadMethod if TYPE_CHECKING or _coconut_type(BadMethod) is _coconut_type else _coconut_checkable(BadMethod)):  #95 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, BadMethod, 'BadMethod', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #95 (line in Coconut source)
                        _coconut_match_check_1 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, BadMethod, 'BadMethod', 1, ())  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)

                return status405  #95 (line in Coconut source)



        if not _coconut_match_check_1:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getStatus', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #85 (line in Coconut source)




if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def evaluateContent(content: Content) -> IO[Either[ErrorResponse, Content]]:  #98 (line in Coconut source)
        """
    evaluateContent :: Content -> IO (Either ErrorResponse Content)
    -- makes what's in memory, so that it has a length, and so that errors in
    --  it are found before anything is sent
    """  #98 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, ContentBuilder, 'ContentBuilder', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        if _coconut.isinstance(content, ContentBuilder):  #105 (line in Coconut source)
            builder = _coconut.data_fields_tuple(_coconut.fields_of(ContentBuilder)(content))[0]  #105 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(ContentBuilder)(content))[1]  #105 (line in Coconut source)
            return catchAny(  #105 (line in Coconut source)
                IO(lambda: toLazyByteString(builder)).__fmap__(  #106 (line in Coconut source)
                    lambda body: Right(  #107 (line in Coconut source)
                        ContentBuilder(byteString(body), Just(maybe(len(body), ident, size))))),  #108 (line in Coconut source)
                lambda exc: IO.__pure__(Left(InternalError(str(exc)))))  #111 (line in Coconut source)
        return IO.__pure__(Right(content))  #113 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 content', {"content": 'Content', "return": 'IO[Either[ErrorResponse, Content]]'})  #98 (line in Coconut source)
    def evaluateContent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """
    evaluateContent :: Content -> IO (Either ErrorResponse Content)
    -- makes what's in memory, so that it has a length, and so that errors in
    --  it are found before anything is sent
    """  #98 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_2:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, ContentBuilder if TYPE_CHECKING or _coconut_type(ContentBuilder) is _coconut_type else _coconut_checkable(ContentBuilder)):  #105 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, ContentBuilder, 'ContentBuilder', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_19[0]  #105 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_19[1]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_2 = True  #105 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #105 (line in Coconut source)
                        _coconut_match_check_2 = None  #105 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, ContentBuilder, 'ContentBuilder', 2, ())  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #105 (line in Coconut source)
                size = _coconut_match_set_name_size  #105 (line in Coconut source)

                return _coconut_tail_call_of(catchAny)(  #105 (line in Coconut source)
                    IO(lambda: toLazyByteString(builder)).__fmap__(  #106 (line in Coconut source)
                        lambda body: Right(  #107 (line in Coconut source)
                            ContentBuilder(byteString(body), Just(maybe(len(body), ident, size))))),  #108 (line in Coconut source)
                    lambda exc: IO.__pure__(Left(InternalError(str(exc)))))  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("content" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("content")  #113 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_20  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                content = _coconut_match_set_name_content  #113 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(Right(content))  #113 (line in Coconut source)



        if not _coconut_match_check_2:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def evaluateContent', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #98 (line in Coconut source)




if TYPE_CHECKING:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def yarToResponse(answer: YesodResponse, save: SaveSession, yreq: YesodRequest, req: Request, state: InternalState, respond: _coconut.typing.Callable[[Response], IO[ResponseReceived]]) -> IO[ResponseReceived]:  #116 (line in Coconut source)
        """
    yarToResponse ::
        YesodResponse -> (SessionMap -> IO [Header]) -> YesodRequest -> Request -> InternalState
        -> (Response -> IO ResponseReceived) -> IO ResponseReceived
    """  #116 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #116 (line in Coconut source)
            if _coconut.isinstance(answer, _coconut.unhandled_data_type(YRWai, 1)[0] or YRWai) or _coconut.isinstance(answer, _coconut.unhandled_data_type(YRWaiApp, 1)[0] or YRWaiApp) or _coconut.isinstance(answer, _coconut.unhandled_data_type(YRPlain, 5)[0] or YRPlain):  #116 (line in Coconut source)
                pass  #116 (line in Coconut source)
            else:  #116 (line in Coconut source)
                _coconut.match_must_be_total(answer)  #116 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, YRWai, 'YRWai', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, YRWaiApp, 'YRWaiApp', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, YRPlain, 'YRPlain', 5)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        if _coconut.isinstance(answer, YRWai):  #130 (line in Coconut source)
            response = _coconut.data_fields_tuple(_coconut.fields_of(YRWai)(answer))[0]  #130 (line in Coconut source)
            return respond(response)  #130 (line in Coconut source)
        if _coconut.isinstance(answer, YRWaiApp):  #131 (line in Coconut source)
            app = _coconut.data_fields_tuple(_coconut.fields_of(YRWaiApp)(answer))[0]  #131 (line in Coconut source)
            return app(req, respond)  #131 (line in Coconut source)
        if _coconut.isinstance(answer, YRPlain):  #132 (line in Coconut source)
            session = _coconut.data_fields_tuple(_coconut.fields_of(YRPlain)(answer))[4]  #132 (line in Coconut source)
            _coconut_case_answer_0 = answer  #132 (line in Coconut source)
            _coconut_where_with_token_0 = maybe(  #147 (line in Coconut source)
                session, lambda token: _coconut_frozendict({**session, tokenKey: token.encode()}), yreq.reqToken)  #148 (line in Coconut source)


            return save(_coconut_where_with_token_0).__bind__(  #133 (line in Coconut source)
                lambda from_session: respond(  #134 (line in Coconut source)
                    _response(  #135 (line in Coconut source)
                        _coconut_case_answer_0, [  #136 (line in Coconut source)
                            (hContentType, _coconut_case_answer_0.contentType),  #138 (line in Coconut source)
                            *map(headerToPair, from_session),  #139 (line in Coconut source)
                            *map(headerToPair, _coconut_case_answer_0.headers)],  #140 (line in Coconut source)
                        _coconut_case_answer_0.content,  #142 (line in Coconut source)
                        state)))  #143 (line in Coconut source)

        raise _coconut.NotImplementedError  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_match_params('0 answer, save, yreq, req, state, respond', {"answer": 'YesodResponse', "save": 'SaveSession', "yreq": 'YesodRequest', "req": 'Request', "state": 'InternalState', "respond": '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', "return": 'IO[ResponseReceived]'})  #116 (line in Coconut source)
    def yarToResponse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """
    yarToResponse ::
        YesodResponse -> (SessionMap -> IO [Header]) -> YesodRequest -> Request -> InternalState
        -> (Response -> IO ResponseReceived) -> IO ResponseReceived
    """  #116 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #116 (line in Coconut source)
        if not _coconut_match_check_3:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 5) != ("respond" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("respond")  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, YRWai if TYPE_CHECKING or _coconut_type(YRWai) is _coconut_type else _coconut_checkable(YRWai)):  #130 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, YRWai, 'YRWai', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    _coconut_match_set_name_respond = _coconut_match_temp_22  #130 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_response = _coconut_match_temp_23[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_3 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #130 (line in Coconut source)
                        _coconut_match_check_3 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_21, YRWai, 'YRWai', 1, ())  #130 (line in Coconut source)
            if _coconut_match_check_3:  #130 (line in Coconut source)
                response = _coconut_match_set_name_response  #130 (line in Coconut source)
                respond = _coconut_match_set_name_respond  #130 (line in Coconut source)

                return _coconut_tail_call_of(respond)(response)  #130 (line in Coconut source)

        if not _coconut_match_check_3:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("req" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("respond" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[3]  #131 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("respond")  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, YRWaiApp if TYPE_CHECKING or _coconut_type(YRWaiApp) is _coconut_type else _coconut_checkable(YRWaiApp)):  #131 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, YRWaiApp, 'YRWaiApp', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    _coconut_match_set_name_respond = _coconut_match_temp_25  #131 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_app = _coconut_match_temp_26[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_3 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #131 (line in Coconut source)
                        _coconut_match_check_3 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_24, YRWaiApp, 'YRWaiApp', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_3:  #131 (line in Coconut source)
                app = _coconut_match_set_name_app  #131 (line in Coconut source)
                req = _coconut_match_set_name_req  #131 (line in Coconut source)
                respond = _coconut_match_set_name_respond  #131 (line in Coconut source)

                return _coconut_tail_call_of(app)(req, respond)  #131 (line in Coconut source)

        if not _coconut_match_check_3:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ("answer" not in _coconut_match_kwargs) and ("save" not in _coconut_match_kwargs) and ("yreq" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("respond" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_set_name_answer = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_set_name_save = _coconut_match_args[1]  #132 (line in Coconut source)
                _coconut_match_set_name_yreq = _coconut_match_args[2]  #132 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("state")  #132 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("respond")  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, YRPlain if TYPE_CHECKING or _coconut_type(YRPlain) is _coconut_type else _coconut_checkable(YRPlain)):  #132 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_27, YRPlain, 'YRPlain', 5)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_28  #132 (line in Coconut source)
                    _coconut_match_set_name_respond = _coconut_match_temp_29  #132 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_session = _coconut_match_temp_30[4]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_3 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #132 (line in Coconut source)
                        _coconut_match_check_3 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_27, YRPlain, 'YRPlain', 5, ())  #132 (line in Coconut source)
            if _coconut_match_check_3:  #132 (line in Coconut source)
                answer = _coconut_match_set_name_answer  #132 (line in Coconut source)
                session = _coconut_match_set_name_session  #132 (line in Coconut source)
                save = _coconut_match_set_name_save  #132 (line in Coconut source)
                yreq = _coconut_match_set_name_yreq  #132 (line in Coconut source)
                state = _coconut_match_set_name_state  #132 (line in Coconut source)
                respond = _coconut_match_set_name_respond  #132 (line in Coconut source)

                _coconut_where_with_token_0 = maybe(  #147 (line in Coconut source)
                    session, lambda token: _coconut_frozendict({**session, tokenKey: token.encode()}), yreq.reqToken)  #148 (line in Coconut source)


                return _coconut_tail_call_of(save(_coconut_where_with_token_0).__bind__)(  #133 (line in Coconut source)
                    lambda from_session: respond(  #134 (line in Coconut source)
                        _response(  #135 (line in Coconut source)
                            answer, [  #136 (line in Coconut source)
                                (hContentType, answer.contentType),  #138 (line in Coconut source)
                                *map(headerToPair, from_session),  #139 (line in Coconut source)
                                *map(headerToPair, answer.headers)],  #140 (line in Coconut source)
                            answer.content,  #142 (line in Coconut source)
                            state)))  #143 (line in Coconut source)


        if not _coconut_match_check_3:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def yarToResponse', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #116 (line in Coconut source)




if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _response(answer: YRPlain, headers: _coconut.typing.Sequence[(_coconut.typing.Tuple[CI[bytes], bytes])], content: Content, state: InternalState) -> Response:  #152 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #152 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(ContentBuilder, 2)[0] or ContentBuilder) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentFile, 2)[0] or ContentFile) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentSource, 1)[0] or ContentSource) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentDontEvaluate, 1)[0] or ContentDontEvaluate):  #152 (line in Coconut source)
                pass  #152 (line in Coconut source)
            else:  #152 (line in Coconut source)
                _coconut.match_must_be_total(content)  #152 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, ContentBuilder, 'ContentBuilder', 2)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, ContentFile, 'ContentFile', 2)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, ContentSource, 'ContentSource', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, ContentDontEvaluate, 'ContentDontEvaluate', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        if _coconut.isinstance(content, ContentBuilder):  #159 (line in Coconut source)
            builder = _coconut.data_fields_tuple(_coconut.fields_of(ContentBuilder)(content))[0]  #159 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(ContentBuilder)(content))[1]  #159 (line in Coconut source)
            return responseBuilder(  #159 (line in Coconut source)
                _status_of(answer),  #160 (line in Coconut source)
                [*maybe([], lambda n: [(hContentLength, str(n).encode()),], size), *headers],  #161 (line in Coconut source)
                builder)  #162 (line in Coconut source)
        if _coconut.isinstance(content, ContentFile):  #164 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(ContentFile)(content))[0]  #164 (line in Coconut source)
            part = _coconut.data_fields_tuple(_coconut.fields_of(ContentFile)(content))[1]  #164 (line in Coconut source)
            return responseFile(_status_of(answer), headers, path, part)  #165 (line in Coconut source)
        if _coconut.isinstance(content, ContentSource):  #166 (line in Coconut source)
            source = _coconut.data_fields_tuple(_coconut.fields_of(ContentSource)(content))[0]  #166 (line in Coconut source)
            return responseStream(  #166 (line in Coconut source)
                _status_of(answer),  #167 (line in Coconut source)
                headers,  #168 (line in Coconut source)
                lambda write, flush:  #169 (line in Coconut source)
                (runInternalState)(  #177 (line in Coconut source)
                runConduit((_coconut_op_U2e_U7c)(  #169 (line in Coconut source)
                    source,  #170 (line in Coconut source)
                    _C.mapM_(  #171 (line in Coconut source)
                        lambda chunk: liftIO(  #172 (line in Coconut source)
                            flush if (isinstance)(chunk, Flush_) else write(chunk.x)))))  #173 (line in Coconut source)
                , state))  #177 (line in Coconut source)
        if _coconut.isinstance(content, ContentDontEvaluate):  #179 (line in Coconut source)
            _coconut_case_content_0 = _coconut.data_fields_tuple(_coconut.fields_of(ContentDontEvaluate)(content))[0]  #179 (line in Coconut source)
            return _response(answer, headers, _coconut_case_content_0, state)  #180 (line in Coconut source)


        raise _coconut.NotImplementedError  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('3 answer, headers, content, state', {"answer": 'YRPlain', "headers": '_coconut.typing.Sequence[(_coconut.typing.Tuple[CI[bytes], bytes])]', "content": 'Content', "state": 'InternalState', "return": 'Response'})  #152 (line in Coconut source)
    def _response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
        if not _coconut_match_check_4:  #159 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("answer" not in _coconut_match_kwargs) and ("headers" not in _coconut_match_kwargs):  #159 (line in Coconut source)
                _coconut_match_set_name_answer = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_match_args[1]  #159 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, ContentBuilder if TYPE_CHECKING or _coconut_type(ContentBuilder) is _coconut_type else _coconut_checkable(ContentBuilder)):  #159 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, ContentBuilder, 'ContentBuilder', 2)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #159 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_32[0]  #159 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_32[1]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_4 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #159 (line in Coconut source)
                        _coconut_match_check_4 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_31, ContentBuilder, 'ContentBuilder', 2, ())  #159 (line in Coconut source)
            if _coconut_match_check_4:  #159 (line in Coconut source)
                answer = _coconut_match_set_name_answer  #159 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #159 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #159 (line in Coconut source)
                size = _coconut_match_set_name_size  #159 (line in Coconut source)

                return _coconut_tail_call_of(responseBuilder)(  #159 (line in Coconut source)
                    _status_of(answer),  #160 (line in Coconut source)
                    [*maybe([], lambda n: [(hContentLength, str(n).encode()),], size), *headers],  #161 (line in Coconut source)
                    builder)  #162 (line in Coconut source)

        if not _coconut_match_check_4:  #164 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("answer" not in _coconut_match_kwargs) and ("headers" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_answer = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_match_args[1]  #164 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, ContentFile if TYPE_CHECKING or _coconut_type(ContentFile) is _coconut_type else _coconut_checkable(ContentFile)):  #164 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, ContentFile, 'ContentFile', 2)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_34[0]  #164 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_34[1]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_4 = True  #164 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #164 (line in Coconut source)
                        _coconut_match_check_4 = None  #164 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_33, ContentFile, 'ContentFile', 2, ())  #164 (line in Coconut source)
            if _coconut_match_check_4:  #164 (line in Coconut source)
                answer = _coconut_match_set_name_answer  #164 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #164 (line in Coconut source)
                path = _coconut_match_set_name_path  #164 (line in Coconut source)
                part = _coconut_match_set_name_part  #164 (line in Coconut source)

                return _coconut_tail_call_of(responseFile)(_status_of(answer), headers, path, part)  #165 (line in Coconut source)

        if not _coconut_match_check_4:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("answer" not in _coconut_match_kwargs) and ("headers" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_set_name_answer = _coconut_match_args[0]  #166 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_match_args[1]  #166 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #166 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, ContentSource if TYPE_CHECKING or _coconut_type(ContentSource) is _coconut_type else _coconut_checkable(ContentSource)):  #166 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, ContentSource, 'ContentSource', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_36  #166 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_37[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_4 = True  #166 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #166 (line in Coconut source)
                        _coconut_match_check_4 = None  #166 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_35, ContentSource, 'ContentSource', 1, ())  #166 (line in Coconut source)
            if _coconut_match_check_4:  #166 (line in Coconut source)
                answer = _coconut_match_set_name_answer  #166 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #166 (line in Coconut source)
                source = _coconut_match_set_name_source  #166 (line in Coconut source)
                state = _coconut_match_set_name_state  #166 (line in Coconut source)

                return _coconut_tail_call_of(responseStream)(  #166 (line in Coconut source)
                    _status_of(answer),  #167 (line in Coconut source)
                    headers,  #168 (line in Coconut source)
                    lambda write, flush:  #169 (line in Coconut source)
                    (runInternalState)(  #177 (line in Coconut source)
                    runConduit((_coconut_op_U2e_U7c)(  #169 (line in Coconut source)
                        source,  #170 (line in Coconut source)
                        _C.mapM_(  #171 (line in Coconut source)
                            lambda chunk: liftIO(  #172 (line in Coconut source)
                                flush if (isinstance)(chunk, Flush_) else write(chunk.x)))))  #173 (line in Coconut source)
                    , state))  #177 (line in Coconut source)

        if not _coconut_match_check_4:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("answer" not in _coconut_match_kwargs) and ("headers" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_set_name_answer = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_match_args[1]  #179 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2]  #179 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, ContentDontEvaluate if TYPE_CHECKING or _coconut_type(ContentDontEvaluate) is _coconut_type else _coconut_checkable(ContentDontEvaluate)):  #179 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, ContentDontEvaluate, 'ContentDontEvaluate', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_39  #179 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_40[0]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_4 = True  #179 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #179 (line in Coconut source)
                        _coconut_match_check_4 = None  #179 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_38, ContentDontEvaluate, 'ContentDontEvaluate', 1, ())  #179 (line in Coconut source)
            if _coconut_match_check_4:  #179 (line in Coconut source)
                answer = _coconut_match_set_name_answer  #179 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #179 (line in Coconut source)
                content = _coconut_match_set_name_content  #179 (line in Coconut source)
                state = _coconut_match_set_name_state  #179 (line in Coconut source)

                return _coconut_tail_call_of(_response)(answer, headers, content, state)  #180 (line in Coconut source)



        if not _coconut_match_check_4:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _response', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #152 (line in Coconut source)




def _status_of(answer: YRPlain) -> Status:  #183 (line in Coconut source)
    return status200 if answer.status == defaultStatus else answer.status  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_status_of)  #183 (line in Coconut source)


__all__ = [  #187 (line in Coconut source)
    "defaultStatus",  #188 (line in Coconut source)
    "evaluateContent",  #189 (line in Coconut source)
    "getStatus",  #190 (line in Coconut source)
    "headerToPair",  #191 (line in Coconut source)
    "yarToResponse"]  #192 (line in Coconut source)
