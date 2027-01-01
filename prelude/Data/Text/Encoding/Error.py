#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f7cd121

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/Text/Encoding/Error.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Text.Encoding.Error: what to do about invalid input, for the decode
functions of Data.Text.Encoding whose names end in With.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)

#: data UnicodeException = DecodeError String (Maybe Word8) | EncodeError String (Maybe Char)
UnicodeException = UnicodeError  #11 (line in Coconut source)
DecodeError = UnicodeDecodeError  #12 (line in Coconut source)
EncodeError = UnicodeEncodeError  #13 (line in Coconut source)

#: type OnError a b = String -> Maybe a -> Maybe b
#: -- given a description of what's wrong and the invalid byte (or character),
#: --  if there is one, what to replace it with, or Nothing to leave it out
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #18 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    OnError = _coconut.TypeAliasType("OnError", '_coconut.typing.Callable[[str, Maybe[_coconut_typevar_A_0]], Maybe[_coconut_typevar_B_0]]', type_params=(_coconut_typevar_A_0, _coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    OnError = _coconut_type_alias('OnError', '_coconut.typing.Callable[[str, Maybe[_coconut_typevar_A_0]], Maybe[_coconut_typevar_B_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0, _coconut_typevar_B_0,))  #18 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    OnDecodeError = _coconut.TypeAliasType("OnDecodeError", 'OnError[int, str]')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    OnDecodeError = _coconut_type_alias('OnDecodeError', 'OnError[int, str]', _coconut.globals())  #19 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    OnEncodeError = _coconut.TypeAliasType("OnEncodeError", 'OnError[str, int]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    OnEncodeError = _coconut_type_alias('OnEncodeError', 'OnError[str, int]', _coconut.globals())  #20 (line in Coconut source)



@_coconut_tco  #23 (line in Coconut source)
def lenientDecode(msg: str, byte: Maybe[int]) -> Maybe[str]:  #23 (line in Coconut source)
    """
    lenientDecode :: OnDecodeError
    -- replaces an invalid byte with U+FFFD
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(Just)("\ufffd")  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lenientDecode)  #23 (line in Coconut source)


def _strict(verb: str, kind: str, msg: str, x: T.Any) -> T.Any:  #31 (line in Coconut source)
    raise UnicodeException(f"Cannot {verb} {kind}{x}: {msg}")  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strict)  #31 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def strictDecode(msg: str, byte: Maybe[int]) -> Maybe[str]:  #35 (line in Coconut source)
        """
    strictDecode :: OnDecodeError
    -- raises a UnicodeException
    """  #35 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #35 (line in Coconut source)
            if _coconut.isinstance(byte, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(byte, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #35 (line in Coconut source)
                pass  #35 (line in Coconut source)
            else:  #35 (line in Coconut source)
                _coconut.match_must_be_total(byte)  #35 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        if _coconut.isinstance(byte, Just):  #41 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Just)(byte))[0]  #41 (line in Coconut source)
            return _strict("decode", "byte ", msg, f"'\\x{b:02x}'")  #41 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #42 (line in Coconut source)
        if _coconut.is_instance(byte, _coconut_case_instance_0):  #42 (line in Coconut source)
            return _strict("decode", "input", msg, "")  #42 (line in Coconut source)


        raise _coconut.NotImplementedError  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    @_coconut_match_params('2 msg, byte', {"msg": 'str', "byte": 'Maybe[int]', "return": 'Maybe[str]'})  #35 (line in Coconut source)
    def strictDecode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
        """
    strictDecode :: OnDecodeError
    -- raises a UnicodeException
    """  #35 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #41 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #41 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_1[0]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #41 (line in Coconut source)
                        _coconut_match_check_0 = None  #41 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #41 (line in Coconut source)
                b = _coconut_match_set_name_b  #41 (line in Coconut source)

                return _coconut_tail_call_of(_strict)("decode", "byte ", msg, f"'\\x{b:02x}'")  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #42 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #42 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #42 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #42 (line in Coconut source)
                        _coconut_match_check_0 = None  #42 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #42 (line in Coconut source)

                return _coconut_tail_call_of(_strict)("decode", "input", msg, "")  #42 (line in Coconut source)



        if not _coconut_match_check_0:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def strictDecode', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #35 (line in Coconut source)




if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def strictEncode(msg: str, char: Maybe[str]) -> Maybe[int]:  #45 (line in Coconut source)
        """
    strictEncode :: OnEncodeError
    -- raises a UnicodeException
    """  #45 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #45 (line in Coconut source)
            if _coconut.isinstance(char, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(char, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #45 (line in Coconut source)
                pass  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                _coconut.match_must_be_total(char)  #45 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        if _coconut.isinstance(char, Just):  #51 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(Just)(char))[0]  #51 (line in Coconut source)
            return _strict("encode", "character ", msg, f"'\\x{ord(c):02x}'")  #51 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #52 (line in Coconut source)
        if _coconut.is_instance(char, _coconut_case_instance_1):  #52 (line in Coconut source)
            return _strict("encode", "input", msg, "")  #52 (line in Coconut source)


        raise _coconut.NotImplementedError  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('2 msg, char', {"msg": 'str', "char": 'Maybe[str]', "return": 'Maybe[int]'})  #45 (line in Coconut source)
    def strictEncode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
        """
    strictEncode :: OnEncodeError
    -- raises a UnicodeException
    """  #45 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        if not _coconut_match_check_1:  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #51 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #51 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_5[0]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_1 = True  #51 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #51 (line in Coconut source)
                        _coconut_match_check_1 = None  #51 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #51 (line in Coconut source)
                c = _coconut_match_set_name_c  #51 (line in Coconut source)

                return _coconut_tail_call_of(_strict)("encode", "character ", msg, f"'\\x{ord(c):02x}'")  #51 (line in Coconut source)

        if not _coconut_match_check_1:  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("msg" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #52 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_1 = True  #52 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #52 (line in Coconut source)
                        _coconut_match_check_1 = None  #52 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #52 (line in Coconut source)

                return _coconut_tail_call_of(_strict)("encode", "input", msg, "")  #52 (line in Coconut source)



        if not _coconut_match_check_1:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def strictEncode', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #45 (line in Coconut source)




def ignore(msg: str, x: Maybe[T.Any]) -> Maybe[T.Any]:  #55 (line in Coconut source)
    """
    ignore :: OnError a b
    -- leaves out an invalid byte
    """  #59 (line in Coconut source)
    return nothing  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignore)  #55 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #63 (line in Coconut source)

def replace(x: _coconut_typevar_B_1) -> _coconut.typing.Callable[[str, Maybe[T.Any]], Maybe[_coconut_typevar_B_1]]:  #63 (line in Coconut source)
    """
    replace :: b -> OnError a b
    """  #66 (line in Coconut source)
    return lambda msg, _: Just(x)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #63 (line in Coconut source)


__all__ = [  #70 (line in Coconut source)
    "UnicodeException",  #71 (line in Coconut source)
    "DecodeError",  #72 (line in Coconut source)
    "EncodeError",  #73 (line in Coconut source)
    "OnError",  #74 (line in Coconut source)
    "OnDecodeError",  #75 (line in Coconut source)
    "OnEncodeError",  #76 (line in Coconut source)
    "lenientDecode",  #77 (line in Coconut source)
    "strictDecode",  #78 (line in Coconut source)
    "strictEncode",  #79 (line in Coconut source)
    "ignore",  #80 (line in Coconut source)
    "replace"]  #81 (line in Coconut source)
