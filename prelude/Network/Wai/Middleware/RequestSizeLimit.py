#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd97c61e8

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Network/Wai/Middleware/RequestSizeLimit.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.RequestSizeLimit (from the wai-extra package): turning
away requests that are too big.

    requestSizeLimitMiddleware(defaultRequestSizeLimitSettings)     # 2 MB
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



from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.Control.Exception import catch  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import requestEntityTooLarge413  #12 (line in Coconut source)
from prelude.Network.Wai import Application  #13 (line in Coconut source)
from prelude.Network.Wai import ChunkedBody  #13 (line in Coconut source)
from prelude.Network.Wai import KnownLength  #13 (line in Coconut source)
from prelude.Network.Wai import Middleware  #13 (line in Coconut source)
from prelude.Network.Wai import Request  #13 (line in Coconut source)
from prelude.Network.Wai import RequestBodyLength  #13 (line in Coconut source)
from prelude.Network.Wai import Response  #13 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #13 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #13 (line in Coconut source)
from prelude.Network.Wai.Request import RequestSizeException  #24 (line in Coconut source)
from prelude.Network.Wai.Request import requestSizeCheck  #24 (line in Coconut source)


class RequestSizeLimitSettings(_coconut.NamedTuple("RequestSizeLimitSettings", [("maxLengthForRequest", '_coconut.typing.Callable[[Request], IO[Maybe[int]]]'), ("onLengthExceeded", '_coconut.typing.Callable[[int], Middleware]')])):  #27 (line in Coconut source)
    """
    data RequestSizeLimitSettings
    """  #33 (line in Coconut source)


    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('maxLengthForRequest', 'onLengthExceeded')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        maxLengthForRequest: _coconut.typing.Callable[[Request], IO[Maybe[int]]]  #27 (line in Coconut source)
        onLengthExceeded: _coconut.typing.Callable[[int], Middleware]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxLengthForRequest, onLengthExceeded,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxLengthForRequest', 'onLengthExceeded'))  #27 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    def _described(size: RequestBodyLength) -> bytes:  #36 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #36 (line in Coconut source)
            if _coconut.isinstance(size, _coconut.unhandled_data_type(KnownLength, 1)[0] or KnownLength) or _coconut.isinstance(size, _coconut.unhandled_data_type(ChunkedBody, 0)[0] or ChunkedBody):  #36 (line in Coconut source)
                pass  #36 (line in Coconut source)
            else:  #36 (line in Coconut source)
                _coconut.match_must_be_total(size)  #36 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, KnownLength, 'KnownLength', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ChunkedBody, 'ChunkedBody', 0)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        if _coconut.isinstance(size, KnownLength):  #38 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(KnownLength)(size))[0]  #38 (line in Coconut source)
            return b"%d bytes." % n  #38 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ChunkedBody, _coconut.typing.cast(ChunkedBody, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
        if _coconut.is_instance(size, _coconut_case_instance_0):  #40 (line in Coconut source)
            return (b"split into chunks, whose total size is unknown, but exceeded the limit.")  #40 (line in Coconut source)


        raise _coconut.NotImplementedError  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    @_coconut_match_params('1 size', {"size": 'RequestBodyLength', "return": 'bytes'})  #36 (line in Coconut source)
    def _described(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, KnownLength if TYPE_CHECKING or _coconut_type(KnownLength) is _coconut_type else _coconut_checkable(KnownLength)):  #38 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, KnownLength, 'KnownLength', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #38 (line in Coconut source)
                        _coconut_match_check_0 = None  #38 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, KnownLength, 'KnownLength', 1, ())  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                n = _coconut_match_set_name_n  #38 (line in Coconut source)

                return b"%d bytes." % n  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ChunkedBody if TYPE_CHECKING or _coconut_type(ChunkedBody) is _coconut_type else _coconut_checkable(ChunkedBody)):  #39 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ChunkedBody, 'ChunkedBody', 0)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #39 (line in Coconut source)
                        _coconut_match_check_0 = None  #39 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, ChunkedBody, 'ChunkedBody', 0, ())  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)

                return (b"split into chunks, whose total size is unknown, but exceeded the limit.")  #40 (line in Coconut source)



        if not _coconut_match_check_0:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _described', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #36 (line in Coconut source)




@_coconut_tco  #44 (line in Coconut source)
def _too_large(limit: int, size: RequestBodyLength) -> Response:  #44 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(requestEntityTooLarge413, [("Content-Type", "text/plain"),], (  #45 (line in Coconut source)
        b"Request body too large to be processed. The maximum size is %d bytes; your request body was " % limit  #46 (line in Coconut source)
        + _described(size)))  #47 (line in Coconut source)


#: defaultRequestSizeLimitSettings :: RequestSizeLimitSettings
#: -- 2 MB
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_too_large)  #44 (line in Coconut source)


defaultRequestSizeLimitSettings: RequestSizeLimitSettings = RequestSizeLimitSettings(  #53 (line in Coconut source)
    const(IO.__pure__(Just(2 * 1024 * 1024))),  #54 (line in Coconut source)
    lambda limit: lambda _app: lambda req, respond: respond(  #55 (line in Coconut source)
        _too_large(limit, req.requestBodyLength)))  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def setMaxLengthForRequest(  #61 (line in Coconut source)
    func: _coconut.typing.Callable[[Request], IO[Maybe[int]]],  #62 (line in Coconut source)
    settings: RequestSizeLimitSettings  #63 (line in Coconut source)
    ) -> RequestSizeLimitSettings:  #64 (line in Coconut source)
    """
    setMaxLengthForRequest :: (Request -> IO (Maybe Word64)) -> RequestSizeLimitSettings -> RequestSizeLimitSettings
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(maxLengthForRequest=func)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaxLengthForRequest)  #61 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def setOnLengthExceeded(  #71 (line in Coconut source)
    func: _coconut.typing.Callable[[int], Middleware],  #72 (line in Coconut source)
    settings: RequestSizeLimitSettings  #73 (line in Coconut source)
    ) -> RequestSizeLimitSettings:  #74 (line in Coconut source)
    """
    setOnLengthExceeded :: (Word64 -> Middleware) -> RequestSizeLimitSettings -> RequestSizeLimitSettings
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(onLengthExceeded=func)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnLengthExceeded)  #71 (line in Coconut source)


def requestSizeLimitMiddleware(settings: RequestSizeLimitSettings) -> Middleware:  #81 (line in Coconut source)
    """
    requestSizeLimitMiddleware :: RequestSizeLimitSettings -> Middleware
    -- if a body turns out to be too big as it's read, reading it throws
    """  #85 (line in Coconut source)
    return lambda app: lambda req, respond: (bind)(settings.maxLengthForRequest(req), _coconut_partial(_limited,  #86 (line in Coconut source)
        settings, app, req, respond))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestSizeLimitMiddleware)  #81 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def _limited(settings: RequestSizeLimitSettings, app: Application, req: Request, respond: _coconut.typing.Callable[[Response], IO[ResponseReceived]], limit: Maybe[int]) -> IO[ResponseReceived]:  #91 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #91 (line in Coconut source)
            if _coconut.isinstance(limit, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(limit, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #91 (line in Coconut source)
                pass  #91 (line in Coconut source)
            else:  #91 (line in Coconut source)
                _coconut.match_must_be_total(limit)  #91 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #99 (line in Coconut source)
        if _coconut.is_instance(limit, _coconut_case_instance_1):  #99 (line in Coconut source)
            return app(req, respond)  #99 (line in Coconut source)
        # (one that says that it's too big is turned away before anything's read)
        if _coconut.isinstance(limit, Just):  #101 (line in Coconut source)
            _coconut_case_limit_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(limit))[0]  #101 (line in Coconut source)
            if _is_over(req, _coconut_case_limit_0):  #101 (line in Coconut source)
                return settings.onLengthExceeded(_coconut_case_limit_0)(app)(req, respond)  #102 (line in Coconut source)
        if _coconut.isinstance(limit, Just):  #103 (line in Coconut source)
            _coconut_case_req_0 = _coconut_case_limit_1 = _coconut_sentinel  #103 (line in Coconut source)
            @_coconut_tco  #103 (line in Coconut source)
            def _coconut_lambda_0(_exc: RequestSizeException):  #106 (line in Coconut source)
                return _coconut_tail_call_of(settings.onLengthExceeded(_coconut_case_limit_1)(app))(_coconut_case_req_0, respond)  #106 (line in Coconut source)
            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #103 (line in Coconut source)
                    lambda: {"RequestSizeException": lambda: RequestSizeException})  #106 (line in Coconut source)



            return catch(  #103 (line in Coconut source)
                (bind)(requestSizeCheck(_coconut_case_limit_1, _coconut_case_req_0), (lambda checked: app(checked, respond))),  #104 (line in Coconut source)
                (_coconut_lambda_0))  #105 (line in Coconut source)


        raise _coconut.NotImplementedError  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('5 settings, app, req, respond, limit', {"settings": 'RequestSizeLimitSettings', "app": 'Application', "req": 'Request', "respond": '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', "limit": 'Maybe[int]', "return": 'IO[ResponseReceived]'})  #91 (line in Coconut source)
    def _limited(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        if not TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_sentinel  #91 (line in Coconut source)
        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("app" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs) and ("respond" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                _coconut_match_set_name_app = _coconut_match_args[1]  #99 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[2]  #99 (line in Coconut source)
                _coconut_match_set_name_respond = _coconut_match_args[3]  #99 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #99 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #99 (line in Coconut source)
                        _coconut_match_check_1 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, Nothing, 'Nothing', 0, ())  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                app = _coconut_match_set_name_app  #99 (line in Coconut source)
                req = _coconut_match_set_name_req  #99 (line in Coconut source)
                respond = _coconut_match_set_name_respond  #99 (line in Coconut source)

                return _coconut_tail_call_of(app)(req, respond)  #99 (line in Coconut source)


        if not _coconut_match_check_1:  #101 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("settings" not in _coconut_match_kwargs) and ("app" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs) and ("respond" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_set_name_app = _coconut_match_args[1]  #101 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[2]  #101 (line in Coconut source)
                _coconut_match_set_name_respond = _coconut_match_args[3]  #101 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[4]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #101 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_limit = _coconut_match_temp_4[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #101 (line in Coconut source)
                        _coconut_match_check_1 = None  #101 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #101 (line in Coconut source)
                app = _coconut_match_set_name_app  #101 (line in Coconut source)
                req = _coconut_match_set_name_req  #101 (line in Coconut source)
                respond = _coconut_match_set_name_respond  #101 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #101 (line in Coconut source)
                if _is_over(req, limit):  #101 (line in Coconut source)

                    return _coconut_tail_call_of(settings.onLengthExceeded(limit)(app))(req, respond)  #102 (line in Coconut source)
                else:  #101 (line in Coconut source)
                    _coconut_match_check_1 = False  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("settings" not in _coconut_match_kwargs) and ("app" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs) and ("respond" not in _coconut_match_kwargs):  #103 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_args[0]  #103 (line in Coconut source)
                _coconut_match_set_name_app = _coconut_match_args[1]  #103 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[2]  #103 (line in Coconut source)
                _coconut_match_set_name_respond = _coconut_match_args[3]  #103 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[4]  #103 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_match_temp_8 or _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #103 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_limit = _coconut_match_temp_9[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #103 (line in Coconut source)
                        _coconut_match_check_1 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #103 (line in Coconut source)
                app = _coconut_match_set_name_app  #103 (line in Coconut source)
                req = _coconut_match_set_name_req  #103 (line in Coconut source)
                respond = _coconut_match_set_name_respond  #103 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #103 (line in Coconut source)

                @_coconut_tco  #103 (line in Coconut source)
                def _coconut_lambda_0(_exc: RequestSizeException):  #106 (line in Coconut source)
                    return _coconut_tail_call_of(settings.onLengthExceeded(limit)(app))(req, respond)  #106 (line in Coconut source)
                if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #103 (line in Coconut source)
                        lambda: {"RequestSizeException": lambda: RequestSizeException})  #106 (line in Coconut source)



                return _coconut_tail_call_of(catch)(  #103 (line in Coconut source)
                    (bind)  #104 (line in Coconut source)
                    (  #103 (line in Coconut source)
                    requestSizeCheck(limit, req), (lambda checked: app(checked, respond))),  #104 (line in Coconut source)
                    (_coconut_lambda_0))  #105 (line in Coconut source)



        if not _coconut_match_check_1:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _limited', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #91 (line in Coconut source)




def _is_over(req: Request, limit: int) -> bool:  #113 (line in Coconut source)
    _coconut_case_match_to_0 = req.requestBodyLength  #114 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
    if TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_match_set_name_size = _coconut.unmatched  #115 (line in Coconut source)
        size = _coconut.unmatched  #115 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, KnownLength if TYPE_CHECKING or _coconut_type(KnownLength) is _coconut_type else _coconut_checkable(KnownLength)):  #115 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, KnownLength, 'KnownLength', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #115 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_match_temp_10[0]  #115 (line in Coconut source)
            _coconut_case_match_check_0 = True  #115 (line in Coconut source)
    if _coconut_case_match_check_0:  #115 (line in Coconut source)
        size = _coconut_match_set_name_size  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
        return size > limit  #115 (line in Coconut source)
    return False  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_over)  #113 (line in Coconut source)


__all__ = [  #119 (line in Coconut source)
    "RequestSizeLimitSettings",  #120 (line in Coconut source)
    "defaultRequestSizeLimitSettings",  #121 (line in Coconut source)
    "setMaxLengthForRequest",  #122 (line in Coconut source)
    "setOnLengthExceeded",  #123 (line in Coconut source)
    "requestSizeLimitMiddleware"]  #124 (line in Coconut source)
