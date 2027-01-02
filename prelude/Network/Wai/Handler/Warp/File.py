#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcab684fb

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Network/Wai/Handler/Warp/File.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Handler.Warp.File: which part of a file to answer a request with.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



import email.utils as _email  #5 (line in Coconut source)
import os as _os  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Data.List import lookup  #9 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRange  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRangeFrom  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRangeFromTo  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRangeSuffix  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAcceptRanges  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentLength  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentRange  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfMatch  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfModifiedSince  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfNoneMatch  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfRange  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfUnmodifiedSince  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hLastModified  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hRange  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hTransferEncoding  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import parseByteRanges  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import notFound404  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import notModified304  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import ok200  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import partialContent206  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import preconditionFailed412  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import requestedRangeNotSatisfiable416  #30 (line in Coconut source)
from prelude.Network.Wai import FilePart  #39 (line in Coconut source)
from prelude.Network.Wai import Request  #39 (line in Coconut source)
from prelude.Network.Wai import Response  #39 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #39 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import plainText  #40 (line in Coconut source)
from prelude.base.classes import bind  #41 (line in Coconut source)
from prelude.base.types import Just  #42 (line in Coconut source)
from prelude.base.types import Maybe  #42 (line in Coconut source)
from prelude.base.types import maybe  #42 (line in Coconut source)
from prelude.base.types import nothing  #42 (line in Coconut source)


# Headers:


def addHeader(name: T.Any, value: bytes, headers: ResponseHeaders) -> ResponseHeaders:  #48 (line in Coconut source)
    """With the header, unless the application gave its own."""  #49 (line in Coconut source)
    return (  #50 (line in Coconut source)
        headers  #51 (line in Coconut source)
        if any((other == name for other, _value in headers))  #52 (line in Coconut source)
        else [*headers, (name, value)])  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHeader)  #48 (line in Coconut source)


def without(names: _coconut.typing.Iterable[T.Any], headers: ResponseHeaders) -> ResponseHeaders:  #57 (line in Coconut source)
    return [header for header in headers if header[0] not in names]  #58 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(without)  #57 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def httpDate(seconds: float) -> bytes:  #65 (line in Coconut source)
    return _coconut_tail_call_of(_email.formatdate(  #65 (line in Coconut source)
        seconds, usegmt=True  #66 (line in Coconut source)
        ).encode)()  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpDate)  #65 (line in Coconut source)


def _seconds_in(name: T.Any, headers: _coconut.typing.Sequence[Header]) -> _coconut.typing.Optional[int]:  #70 (line in Coconut source)
    """The time in a header, if it's there and it's a time."""  #71 (line in Coconut source)
    parsed = _email.parsedate_tz(  #72 (line in Coconut source)
        maybe(b"", ident, lookup(name, headers)).decode("latin-1"))  #73 (line in Coconut source)
    return int(_email.mktime_tz(parsed)) if parsed is not None else None  #75 (line in Coconut source)


#: a status, and, if there's a body, the part of the file that it is
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds_in)  #70 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    _FileAnswer = _coconut.TypeAliasType("_FileAnswer", '(_coconut.typing.Tuple[Status, _coconut.typing.Optional[FilePart]])')  # type: _coconut.typing.TypeAlias  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    _FileAnswer = _coconut_type_alias('_FileAnswer', '(_coconut.typing.Tuple[Status, _coconut.typing.Optional[FilePart]])', _coconut.globals())  #79 (line in Coconut source)



if TYPE_CHECKING:  #82 (line in Coconut source)
    def _range_of(byte_range: ByteRange, size: int) -> (_coconut.typing.Tuple[int, int]):  #82 (line in Coconut source)
        """The first position, and the one after the last, of a range."""  #82 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #82 (line in Coconut source)
            if _coconut.isinstance(byte_range, _coconut.unhandled_data_type(ByteRangeFrom, 1)[0] or ByteRangeFrom) or _coconut.isinstance(byte_range, _coconut.unhandled_data_type(ByteRangeFromTo, 2)[0] or ByteRangeFromTo) or _coconut.isinstance(byte_range, _coconut.unhandled_data_type(ByteRangeSuffix, 1)[0] or ByteRangeSuffix):  #82 (line in Coconut source)
                pass  #82 (line in Coconut source)
            else:  #82 (line in Coconut source)
                _coconut.match_must_be_total(byte_range)  #82 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ByteRangeFrom, 'ByteRangeFrom', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ByteRangeFromTo, 'ByteRangeFromTo', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ByteRangeSuffix, 'ByteRangeSuffix', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeFrom):  #85 (line in Coconut source)
            _coconut_case_start_0 = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeFrom)(byte_range))[0]  #85 (line in Coconut source)
            return (_coconut_case_start_0, size)  #85 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeFromTo):  #86 (line in Coconut source)
            _coconut_case_start_1 = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeFromTo)(byte_range))[0]  #86 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeFromTo)(byte_range))[1]  #86 (line in Coconut source)
            return (_coconut_case_start_1, min(size, end + 1))  #86 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeSuffix):  #87 (line in Coconut source)
            length = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeSuffix)(byte_range))[0]  #87 (line in Coconut source)
            return (max(0, size - length), size)  #87 (line in Coconut source)


        raise _coconut.NotImplementedError  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_match_params('1 byte_range, size', {"byte_range": 'ByteRange', "size": 'int', "return": '(_coconut.typing.Tuple[int, int])'})  #82 (line in Coconut source)
    def _range_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """The first position, and the one after the last, of a range."""  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ByteRangeFrom if TYPE_CHECKING or _coconut_type(ByteRangeFrom) is _coconut_type else _coconut_checkable(ByteRangeFrom)):  #85 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, ByteRangeFrom, 'ByteRangeFrom', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_1  #85 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_2[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #85 (line in Coconut source)
                        _coconut_match_check_0 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ByteRangeFrom, 'ByteRangeFrom', 1, ())  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                start = _coconut_match_set_name_start  #85 (line in Coconut source)
                size = _coconut_match_set_name_size  #85 (line in Coconut source)

                return (start, size)  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ByteRangeFromTo if TYPE_CHECKING or _coconut_type(ByteRangeFromTo) is _coconut_type else _coconut_checkable(ByteRangeFromTo)):  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, ByteRangeFromTo, 'ByteRangeFromTo', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_4  #86 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_5[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_5[1]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #86 (line in Coconut source)
                        _coconut_match_check_0 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, ByteRangeFromTo, 'ByteRangeFromTo', 2, ())  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                start = _coconut_match_set_name_start  #86 (line in Coconut source)
                end = _coconut_match_set_name_end  #86 (line in Coconut source)
                size = _coconut_match_set_name_size  #86 (line in Coconut source)

                return (start, min(size, end + 1))  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ByteRangeSuffix if TYPE_CHECKING or _coconut_type(ByteRangeSuffix) is _coconut_type else _coconut_checkable(ByteRangeSuffix)):  #87 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, ByteRangeSuffix, 'ByteRangeSuffix', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_7  #87 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_8[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #87 (line in Coconut source)
                        _coconut_match_check_0 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, ByteRangeSuffix, 'ByteRangeSuffix', 1, ())  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                length = _coconut_match_set_name_length  #87 (line in Coconut source)
                size = _coconut_match_set_name_size  #87 (line in Coconut source)

                return (max(0, size - length), size)  #87 (line in Coconut source)



        if not _coconut_match_check_0:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _range_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #82 (line in Coconut source)




def _answer_range(header: Maybe[bytes], size: int) -> _FileAnswer:  #90 (line in Coconut source)
    """Only the first of the ranges, if there are several, as Warp does."""  #91 (line in Coconut source)
    _coconut_case_match_to_0 = (bind)(header, parseByteRanges)  #92 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #93 (line in Coconut source)
    if TYPE_CHECKING:  #93 (line in Coconut source)
        _coconut_match_set_name_first = _coconut.unmatched  #93 (line in Coconut source)
        first = _coconut.unmatched  #93 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #93 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #93 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #93 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_10) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0)):  #93 (line in Coconut source)
                _coconut_match_temp_11 = _coconut.list(_coconut_match_temp_10) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_10) is not _coconut.list else _coconut_match_temp_10  #93 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_11) >= 1:  #93 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_11[0]  #93 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #93 (line in Coconut source)
    if _coconut_case_match_check_0:  #93 (line in Coconut source)
        first = _coconut_match_set_name_first  #93 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types))):  #93 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just([first, *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #93 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #93 (line in Coconut source)
        start, end = _range_of(first, size)  #94 (line in Coconut source)
        if start >= end:  #95 (line in Coconut source)
            return (requestedRangeNotSatisfiable416, None)  #96 (line in Coconut source)
        return (  #97 (line in Coconut source)
            ok200 if (start, end) == (0, size) else partialContent206,  #98 (line in Coconut source)
            FilePart(start, end - start, size))  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #101 (line in Coconut source)
        return (requestedRangeNotSatisfiable416, None)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_range)  #90 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def answerFile(req: Request, size: int, modified: int) -> _FileAnswer:  #105 (line in Coconut source)
    """What to send of a file, going by what the client says it has already."""  #106 (line in Coconut source)
    headers = req.requestHeaders  #107 (line in Coconut source)
    has = lambda name: lookup(name, headers) != nothing  #108 (line in Coconut source)
    is_get = req.requestMethod == b"GET"  #109 (line in Coconut source)
    unmodified_since = _seconds_in(hIfUnmodifiedSince, headers)  #110 (line in Coconut source)
    modified_since = _seconds_in(hIfModifiedSince, headers)  #111 (line in Coconut source)
    whole = (ok200, FilePart(0, size, size))  #112 (line in Coconut source)
    if (  #113 (line in Coconut source)
        unmodified_since is not None  #114 (line in Coconut source)
        and not has(hIfMatch)  #115 (line in Coconut source)
        and unmodified_since < modified):  #116 (line in Coconut source)
        return (preconditionFailed412, None)  #118 (line in Coconut source)
    if (  #119 (line in Coconut source)
        modified_since is not None  #120 (line in Coconut source)
        and not has(hIfNoneMatch)  #121 (line in Coconut source)
        and (is_get or req.requestMethod == b"HEAD")  #122 (line in Coconut source)
        and modified_since >= modified):  #123 (line in Coconut source)
        return (notModified304, None)  #125 (line in Coconut source)
    if (  #126 (line in Coconut source)
        not has(hRange)  #127 (line in Coconut source)
        or not is_get  #128 (line in Coconut source)
        or (has(hIfRange) and _seconds_in(hIfRange, headers) != modified)):  #129 (line in Coconut source)
        return whole  #131 (line in Coconut source)
    return _coconut_tail_call_of(_answer_range)(lookup(hRange, headers), size)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(answerFile)  #105 (line in Coconut source)


def partHeaders(part: FilePart, headers: ResponseHeaders) -> ResponseHeaders:  #135 (line in Coconut source)
    offset, length, size = part  #136 (line in Coconut source)
    others = [  #137 (line in Coconut source)
        *without((hContentLength, hTransferEncoding, hAcceptRanges), headers),  #138 (line in Coconut source)
        (hAcceptRanges, b"bytes"),  #139 (line in Coconut source)
        (hContentLength, b"%d" % length)]  #140 (line in Coconut source)
    return (  #142 (line in Coconut source)
        others  #143 (line in Coconut source)
        if length == size  #144 (line in Coconut source)
        else [  #145 (line in Coconut source)
            *others,  #146 (line in Coconut source)
            (hContentRange, b"bytes %d-%d/%d" % (offset, offset + length - 1, size))])  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partHeaders)  #135 (line in Coconut source)


def answeredFile(  #152 (line in Coconut source)
    req: Request,  #153 (line in Coconut source)
    status: Status,  #154 (line in Coconut source)
    headers: ResponseHeaders,  #155 (line in Coconut source)
    path: str,  #156 (line in Coconut source)
    part: Maybe[FilePart]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Status, ResponseHeaders, _coconut.typing.Optional[FilePart]])]:  #157 (line in Coconut source)
    """
    The status and headers of an answer with a file, and the part of the file
    that's its body, if it has one; or None if there's no such file.
    """  #162 (line in Coconut source)
    try:  #163 (line in Coconut source)
        stat = _os.stat(path)  #164 (line in Coconut source)
        with open(path, "rb"):  #165 (line in Coconut source)
            pass  #165 (line in Coconut source)
    except OSError:  #166 (line in Coconut source)
        return None  #167 (line in Coconut source)
    if (isinstance)(part, Just):  #168 (line in Coconut source)
        return (status, partHeaders(part.x, headers), part.x)  #169 (line in Coconut source)
    modified = int(stat.st_mtime)  #170 (line in Coconut source)
    # (what the client has only matters if this would have been a success)
    answer, chosen = (  #172 (line in Coconut source)
        answerFile(req, stat.st_size, modified) if status == ok200  #173 (line in Coconut source)
        else (status, FilePart(0, stat.st_size, stat.st_size)))  #174 (line in Coconut source)
    dated = addHeader(hLastModified, httpDate(modified), headers)  #176 (line in Coconut source)
    return (  #177 (line in Coconut source)
        (answer, partHeaders(chosen, dated), chosen)  #178 (line in Coconut source)
        if chosen is not None  #179 (line in Coconut source)
        else (  #180 (line in Coconut source)
            answer, [  #181 (line in Coconut source)
                *without((hContentLength, hTransferEncoding), dated), *(  #183 (line in Coconut source)
                    [(hContentRange, b"bytes */%d" % stat.st_size),]  #185 (line in Coconut source)
                    if answer == requestedRangeNotSatisfiable416  #186 (line in Coconut source)
                    else []),  #187 (line in Coconut source)
                *([] if answer == notModified304 else [(hContentLength, b"0"),])],  #189 (line in Coconut source)
            None))  #191 (line in Coconut source)


#: what's answered if there's no such file
if not TYPE_CHECKING: _coconut_lazy_annotate_def(answeredFile)  #152 (line in Coconut source)


fileNotFound: Response = responseLBS(notFound404, plainText, b"File not found")  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)


__all__ = [  #200 (line in Coconut source)
    "addHeader",  #201 (line in Coconut source)
    "answeredFile",  #202 (line in Coconut source)
    "answerFile",  #203 (line in Coconut source)
    "fileNotFound",  #204 (line in Coconut source)
    "httpDate",  #205 (line in Coconut source)
    "partHeaders",  #206 (line in Coconut source)
    "without"]  #207 (line in Coconut source)
