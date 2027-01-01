#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2f5cd8db

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/System/FilePath/Manip.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FilePath.Manip: changing files with functions (the filemanip package).

    modifyInPlace(str, .replace("colour", "color"), "notes.txt")

is an IO action that does so to a file. The new version is written next to it first and then
put in its place, so nothing sees half of it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import os as _os  #10 (line in Coconut source)
import tempfile as _tempfile  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.typevars import TypeForm  #16 (line in Coconut source)


@_coconut_tco  #19 (line in Coconut source)
def renameWith(func: _coconut.typing.Callable[[str], str], path: str) -> IO[Unit]:  #19 (line in Coconut source)
    """
    renameWith :: (FilePath -> FilePath) -> FilePath -> IO ()
    -- renames a file to what the function makes of its path
    """  #23 (line in Coconut source)
    return _coconut_tail_call_of(_rename)(path, func(path))  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renameWith)  #19 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def _rename(path: str, new: str) -> IO[Unit]:  #27 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: _os.replace(path, new)))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rename)  #27 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def _read(tp: T.Any, path: str) -> T.Any:  #31 (line in Coconut source)
    with open(path, "rb") as file:  #32 (line in Coconut source)
        content = file.read()  #33 (line in Coconut source)
    if tp is str:  #34 (line in Coconut source)
        return _coconut_tail_call_of(content.decode)("utf-8")  #34 (line in Coconut source)
    return content  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #31 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def modifyWith(  #37 (line in Coconut source)
    after: _coconut.typing.Callable[[str, str], IO[Unit]],  #38 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_0],  #39 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_A_0],  #40 (line in Coconut source)
    path: str  #41 (line in Coconut source)
    ) -> IO[Unit]:  #42 (line in Coconut source)
    """
    modifyWith
      :: Streamable a => (FilePath -> FilePath -> IO ()) -> (a -> a) -> FilePath -> IO ()
    -- writes what func makes of a file's content to a temporary file next to it, with the
    --  same permissions, and gives both paths to after. The type is str (as UTF-8) or
    --  bytes. If anything fails, the temporary file is removed
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _modify(after, tp, func, path))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyWith)  #37 (line in Coconut source)


def _modify(after: T.Any, tp: T.Any, func: T.Any, path: str) -> Unit:  #53 (line in Coconut source)
    if tp not in (str, bytes):  #54 (line in Coconut source)
        raise TypeError(f"files can be changed as str or bytes, not {tp}")  #55 (line in Coconut source)
    new = func(_read(tp, path))  #56 (line in Coconut source)
    handle, temp_path = _tempfile.mkstemp(  #57 (line in Coconut source)
        prefix=_os.path.basename(path), dir=_os.path.dirname(path) or ".")  #58 (line in Coconut source)
    try:  #60 (line in Coconut source)
        with open(handle, "wb") as file:  #61 (line in Coconut source)
            file.write(new.encode("utf-8") if tp is str else new)  #62 (line in Coconut source)
        _os.chmod(temp_path, _os.stat(path).st_mode & 0o777)  #63 (line in Coconut source)
        unIO(after(path, temp_path))  #64 (line in Coconut source)
    except BaseException:  #65 (line in Coconut source)
        if _os.path.exists(temp_path):  #66 (line in Coconut source)
            _os.remove(temp_path)  #67 (line in Coconut source)
        raise  #68 (line in Coconut source)
    return ()  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify)  #53 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def modifyInPlace(tp: TypeForm[_coconut_typevar_A_1], func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_A_1], path: str) -> IO[Unit]:  #72 (line in Coconut source)
    """
    modifyInPlace :: Streamable a => (a -> a) -> FilePath -> IO ()
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(modifyWith)(lambda old, new: _rename(new, old), tp, func, path)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyInPlace)  #72 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def modifyWithBackup(  #79 (line in Coconut source)
    rename: _coconut.typing.Callable[[str], str],  #80 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_2],  #81 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_A_2],  #82 (line in Coconut source)
    path: str  #83 (line in Coconut source)
    ) -> IO[Unit]:  #84 (line in Coconut source)
    """
    modifyWithBackup
      :: Streamable a => (FilePath -> FilePath) -> (a -> a) -> FilePath -> IO ()
    -- keeps the original file by another name: modifyWithBackup((. + ".bak"), …)
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(modifyWith)(  #90 (line in Coconut source)
        lambda old, new: renameWith(rename, old).__bind__(lambda _: _rename(new, old)),  #91 (line in Coconut source)
        tp,  #92 (line in Coconut source)
        func,  #93 (line in Coconut source)
        path)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyWithBackup)  #79 (line in Coconut source)


__all__ = ["renameWith", "modifyWith", "modifyWithBackup", "modifyInPlace"]  #98 (line in Coconut source)
