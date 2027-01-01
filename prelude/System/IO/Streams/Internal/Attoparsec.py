#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x472ece01

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../../prelude-source/System/IO/Streams/Internal/Attoparsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Streams.Internal.Attoparsec (the io-streams package): running
Data.Attoparsec's parsers on streams of either kind.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Control.Monad import when  #12 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Done  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Fail  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import IResult  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Parser  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Partial  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import feed  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parse  #13 (line in Coconut source)
from prelude.System.IO.Streams.Internal import InputStream  #22 (line in Coconut source)
from prelude.System.IO.Streams.Internal import _reading  #22 (line in Coconut source)
from prelude.System.IO.Streams.Internal import unRead  #22 (line in Coconut source)


class ParseException(Exception):  #25 (line in Coconut source)
    """newtype ParseException = ParseException String"""  #26 (line in Coconut source)

    def __str__(self) -> str:  #28 (line in Coconut source)
        return f"Parse exception: {self.args[0]}"  #28 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #28 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #28 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)

@_coconut_tco  #39 (line in Coconut source)
def parseFromStreamInternal(  #31 (line in Coconut source)
    nil: T.Any,  #32 (line in Coconut source)
    parser: Parser[_coconut_typevar_A_0],  #33 (line in Coconut source)
    stream: InputStream[T.Any]  #34 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #35 (line in Coconut source)
    """
    -- runs a parser on a stream, whose pieces are of nil's type, and puts back
    --  what's left
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(  #40 (line in Coconut source)
        stream,  #41 (line in Coconut source)
        _finish(nil, stream, parse(parser, nil)),  #42 (line in Coconut source)
        lambda s: (  #43 (line in Coconut source)
            _fed(nil, stream, parse(parser, s)) if s  #44 (line in Coconut source)
            else parseFromStreamInternal(nil, parser, stream)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFromStreamInternal)  #31 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def _fed(nil: T.Any, stream: InputStream[T.Any], result: IResult) -> IO[T.Any]:  #50 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #50 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Partial, 1)[0] or Partial) or _coconut.isinstance(result, _coconut.unhandled_data_type(Done, 2)[0] or Done) or _coconut.isinstance(result, _coconut.unhandled_data_type(Fail, 3)[0] or Fail):  #50 (line in Coconut source)
                pass  #50 (line in Coconut source)
            else:  #50 (line in Coconut source)
                _coconut.match_must_be_total(result)  #50 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Done, 'Done', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Fail, 'Fail', 3)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        if _coconut.isinstance(result, Partial):  #52 (line in Coconut source)
            _coconut_case_result_0 = result  #52 (line in Coconut source)
            return _reading(  #52 (line in Coconut source)
                stream,  #53 (line in Coconut source)
                _finish(nil, stream, _coconut_case_result_0),  #54 (line in Coconut source)
                lambda s: _fed(nil, stream, feed(_coconut_case_result_0, s) if s else _coconut_case_result_0))  #55 (line in Coconut source)
        if _coconut.isinstance(result, Done):  #57 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.data_fields_tuple(_coconut.fields_of(Done)(result))[0]  #57 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Done)(result))[1]  #57 (line in Coconut source)
            return _put_back(stream, _coconut_case_rest_0).__bind__(lambda _: pure(x))  #57 (line in Coconut source)
        if _coconut.isinstance(result, Fail):  #58 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.data_fields_tuple(_coconut.fields_of(Fail)(result))[0]  #58 (line in Coconut source)
            contexts = _coconut.data_fields_tuple(_coconut.fields_of(Fail)(result))[1]  #58 (line in Coconut source)
            msg = _coconut.data_fields_tuple(_coconut.fields_of(Fail)(result))[2]  #58 (line in Coconut source)
            return _put_back(stream, _coconut_case_rest_1).__bind__(  #58 (line in Coconut source)
                lambda _: throwIO(  #59 (line in Coconut source)
                    ParseException(  #60 (line in Coconut source)
                        (f"[parsing {'/'.join(contexts)}] " if contexts else "") + msg)))  #61 (line in Coconut source)


        raise _coconut.NotImplementedError  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('0 nil, stream, result', {"nil": 'T.Any', "stream": 'InputStream[T.Any]', "result": 'IResult', "return": 'IO[T.Any]'})  #50 (line in Coconut source)
    def _fed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("nil" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stream" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("result" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("nil")  #52 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stream")  #52 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("result")  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Partial if TYPE_CHECKING or _coconut_type(Partial) is _coconut_type else _coconut_checkable(Partial)):  #52 (line in Coconut source)
                    _coconut_match_set_name_nil = _coconut_match_temp_0  #52 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_temp_1  #52 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_2  #52 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #52 (line in Coconut source)
                        _coconut_match_check_0 = None  #52 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Partial, 'Partial', 1, ())  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                nil = _coconut_match_set_name_nil  #52 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #52 (line in Coconut source)
                result = _coconut_match_set_name_result  #52 (line in Coconut source)

                return _coconut_tail_call_of(_reading)(  #52 (line in Coconut source)
                    stream,  #53 (line in Coconut source)
                    _finish(nil, stream, result),  #54 (line in Coconut source)
                    lambda s: _fed(nil, stream, feed(result, s) if s else result))  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("stream" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_args[1]  #57 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #57 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Done, 'Done', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #57 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_5[0]  #57 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #57 (line in Coconut source)
                        _coconut_match_check_0 = None  #57 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Done, 'Done', 2, ())  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #57 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)

                return _coconut_tail_call_of(_put_back(stream, rest).__bind__)(lambda _: pure(x))  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("stream" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_args[1]  #58 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Fail if TYPE_CHECKING or _coconut_type(Fail) is _coconut_type else _coconut_checkable(Fail)):  #58 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Fail, 'Fail', 3)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_7[0]  #58 (line in Coconut source)
                        _coconut_match_set_name_contexts = _coconut_match_temp_7[1]  #58 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_7[2]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #58 (line in Coconut source)
                        _coconut_match_check_0 = None  #58 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Fail, 'Fail', 3, ())  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #58 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #58 (line in Coconut source)
                contexts = _coconut_match_set_name_contexts  #58 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #58 (line in Coconut source)

                return _coconut_tail_call_of(_put_back(stream, rest).__bind__)(  #58 (line in Coconut source)
                    lambda _: throwIO(  #59 (line in Coconut source)
                        ParseException(  #60 (line in Coconut source)
                            (f"[parsing {'/'.join(contexts)}] " if contexts else "") + msg)))  #61 (line in Coconut source)



        if not _coconut_match_check_0:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #50 (line in Coconut source)




if TYPE_CHECKING:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def _finish(nil: T.Any, stream: InputStream[T.Any], result: IResult) -> IO[T.Any]:  #67 (line in Coconut source)
        """What a parser gives at the end of its input."""  #67 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        if _coconut.isinstance(result, Partial):  #70 (line in Coconut source)
            _coconut_case_result_1 = result  #70 (line in Coconut source)
            return _finish(nil, stream, feed(_coconut_case_result_1, nil))  #70 (line in Coconut source)
        return _fed(nil, stream, result)  #71 (line in Coconut source)


else:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    @_coconut_match_params('0 nil, stream, result', {"nil": 'T.Any', "stream": 'InputStream[T.Any]', "result": 'IResult', "return": 'IO[T.Any]'})  #67 (line in Coconut source)
    def _finish(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """What a parser gives at the end of its input."""  #67 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #67 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #67 (line in Coconut source)
        while True:  #67 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #67 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #67 (line in Coconut source)
            if not _coconut_match_check_1:  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("nil" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stream" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("result" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("nil")  #70 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stream")  #70 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("result")  #70 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Partial if TYPE_CHECKING or _coconut_type(Partial) is _coconut_type else _coconut_checkable(Partial)):  #70 (line in Coconut source)
                        _coconut_match_set_name_nil = _coconut_match_temp_8  #70 (line in Coconut source)
                        _coconut_match_set_name_stream = _coconut_match_temp_9  #70 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_10  #70 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #70 (line in Coconut source)
                            if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                _coconut_match_check_1 = True  #70 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #70 (line in Coconut source)
                            _coconut_match_check_1 = None  #70 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_10, Partial, 'Partial', 1, ())  #70 (line in Coconut source)
                if _coconut_match_check_1:  #70 (line in Coconut source)
                    nil = _coconut_match_set_name_nil  #70 (line in Coconut source)
                    stream = _coconut_match_set_name_stream  #70 (line in Coconut source)
                    result = _coconut_match_set_name_result  #70 (line in Coconut source)

                    try:  #70 (line in Coconut source)
                        _coconut_tre_check_0 = _finish is _coconut_recursive_func_0  #70 (line in Coconut source)
                    except _coconut.NameError:  #70 (line in Coconut source)
                        _coconut_tre_check_0 = False  #70 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #70 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(nil, stream, feed(result, nil))  #70 (line in Coconut source)
                        continue  #70 (line in Coconut source)
                    else:  #70 (line in Coconut source)
                        return _coconut_tail_call_of(_finish)(nil, stream, feed(result, nil))  #70 (line in Coconut source)


            if not _coconut_match_check_1:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("nil" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stream" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("result" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("nil")  #71 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stream")  #71 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("result")  #71 (line in Coconut source)
                    _coconut_match_set_name_nil = _coconut_match_temp_12  #71 (line in Coconut source)
                    _coconut_match_set_name_stream = _coconut_match_temp_13  #71 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_14  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_1 = True  #71 (line in Coconut source)
                if _coconut_match_check_1:  #71 (line in Coconut source)
                    nil = _coconut_match_set_name_nil  #71 (line in Coconut source)
                    stream = _coconut_match_set_name_stream  #71 (line in Coconut source)
                    result = _coconut_match_set_name_result  #71 (line in Coconut source)

                    return _coconut_tail_call_of(_fed)(nil, stream, result)  #71 (line in Coconut source)



            if not _coconut_match_check_1:  #67 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _finish', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #67 (line in Coconut source)
            return None  #67 (line in Coconut source)

    _coconut_recursive_func_0 = _finish  #67 (line in Coconut source)



@_coconut_tco  #74 (line in Coconut source)
def _put_back(stream: InputStream[T.Any], rest: T.Any) -> IO[Unit]:  #74 (line in Coconut source)
    return _coconut_tail_call_of(when)(bool(rest), unRead(rest, stream))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_back)  #74 (line in Coconut source)


__all__ = ["parseFromStreamInternal", "ParseException"]  #78 (line in Coconut source)
