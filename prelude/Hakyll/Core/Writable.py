#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x92c15626

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Hakyll/Core/Writable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Writable (the hakyll package): what can be a file of a site.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import noInstance  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Commonmark.Html import Html  #11 (line in Coconut source)
from prelude.Commonmark.Html import renderHtml  #11 (line in Coconut source)
from prelude.Data.ByteString import writeFile as _write_bytes  #12 (line in Coconut source)
from prelude.Data.Text.IO.Utf8 import writeFile  #13 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #14 (line in Coconut source)
from prelude.Lucid.Base import HtmlT  #15 (line in Coconut source)
from prelude.Lucid.Base import renderText  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def write(path: str, item: Item[T.Any]) -> IO[Unit]:  #18 (line in Coconut source)
    """
    write :: Writable a => FilePath -> Item a -> IO ()
    -- a str, bytes, HTML (Lucid's or Commonmark's), (), which isn't written,
    --  or a type with a __write__ method that takes the path
    """  #23 (line in Coconut source)
    return _coconut_tail_call_of(_write)(path, item.itemBody)  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #18 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def _write(path: str, body: T.Any) -> IO[Unit]:  #27 (line in Coconut source)

        _coconut_case_body_0 = body  #29 (line in Coconut source)
        if (defines)(_coconut_case_body_0, "__write__"):  #29 (line in Coconut source)
            return method(_coconut_case_body_0, "__write__")(path)  #29 (line in Coconut source)
        if _coconut.isinstance(body, str):  #30 (line in Coconut source)
            _coconut_case_body_1 = _coconut_sentinel  #30 (line in Coconut source)
            return writeFile(path, _coconut_case_body_1)  #30 (line in Coconut source)
        _coconut_case_item_0 = body  #31 (line in Coconut source)
        if _coconut.bool():  #31 (line in Coconut source)
            _coconut_case_body_2 = _coconut_sentinel  #31 (line in Coconut source)
            return _write_bytes(path, bytes(_coconut_case_body_2))  #31 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((body,)))  #32 (line in Coconut source)
        if _coconut.isinstance(body, _coconut.abc.Sequence) and not _coconut.isinstance(body, (_coconut.str, _coconut.bytes)) and _coconut.len(body) == 0:  #32 (line in Coconut source)
            return pure(())  #32 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Html, _coconut.typing.cast(Html, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #33 (line in Coconut source)
        if _coconut.is_instance(body, _coconut_case_instance_0):  #33 (line in Coconut source)
            _coconut_case_body_3 = _coconut_sentinel  #33 (line in Coconut source)
            return writeFile(path, renderHtml(_coconut_case_body_3))  #33 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(HtmlT, _coconut.typing.cast(HtmlT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #34 (line in Coconut source)
        if _coconut.is_instance(body, _coconut_case_instance_1):  #34 (line in Coconut source)
            _coconut_case_body_4 = _coconut_sentinel  #34 (line in Coconut source)
            return writeFile(path, renderText(_coconut_case_body_4))  #34 (line in Coconut source)
        _coconut_case_body_5 = _coconut_sentinel  #35 (line in Coconut source)
        return noInstance("Writable", _coconut_case_body_5)  #35 (line in Coconut source)


else:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    @_coconut_match_params('0 path, body', {"path": 'str', "body": 'T.Any', "return": 'IO[Unit]'})  #27 (line in Coconut source)
    def _write(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #29 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #29 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_0  #29 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_1  #29 (line in Coconut source)
                if not _coconut_match_kwargs:  #29 (line in Coconut source)
                    _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                path = _coconut_match_set_name_path  #29 (line in Coconut source)
                body = _coconut_match_set_name_body  #29 (line in Coconut source)
                if (defines)(body, "__write__"):  #29 (line in Coconut source)

                    return _coconut_tail_call_of(method(body, "__write__"))(path)  #29 (line in Coconut source)
                else:  #29 (line in Coconut source)
                    _coconut_match_check_0 = False  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #30 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #30 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_2  #30 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, str):  #30 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_3  #30 (line in Coconut source)
                    if not _coconut_match_kwargs:  #30 (line in Coconut source)
                        _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                path = _coconut_match_set_name_path  #30 (line in Coconut source)
                body = _coconut_match_set_name_body  #30 (line in Coconut source)

                return _coconut_tail_call_of(writeFile)(path, body)  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #31 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #31 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_4  #31 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_5, (bytes, bytearray)):  #31 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_5  #31 (line in Coconut source)
                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                        _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                path = _coconut_match_set_name_path  #31 (line in Coconut source)
                body = _coconut_match_set_name_body  #31 (line in Coconut source)

                return _coconut_tail_call_of(_write_bytes)(path, bytes(body))  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 2:  #32 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #32 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  #32 (line in Coconut source)
                        _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #32 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #32 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #33 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #33 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_7  #33 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, Html):  #33 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_8  #33 (line in Coconut source)
                    if not _coconut_match_kwargs:  #33 (line in Coconut source)
                        _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                path = _coconut_match_set_name_path  #33 (line in Coconut source)
                body = _coconut_match_set_name_body  #33 (line in Coconut source)

                return _coconut_tail_call_of(writeFile)(path, renderHtml(body))  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #34 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #34 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_9  #34 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, HtmlT):  #34 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_10  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                path = _coconut_match_set_name_path  #34 (line in Coconut source)
                body = _coconut_match_set_name_body  #34 (line in Coconut source)

                return _coconut_tail_call_of(writeFile)(path, renderText(body))  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("body" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("body")  #35 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_11  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                body = _coconut_match_set_name_body  #35 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Writable", body)  #35 (line in Coconut source)



        if _coconut_match_check_0 is False:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




__all__ = [  #38 (line in Coconut source)
    "write",]  #39 (line in Coconut source)
