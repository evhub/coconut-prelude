#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x13f63c47

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Pipes/Safe/Prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Safe.Prelude: files, and other resources, that are let go of at the end
of a SafeT. (See Pipes.Safe.)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Pipes import Consumer  #10 (line in Coconut source)
from prelude.Pipes import Producer  #10 (line in Coconut source)
from prelude.Pipes import asProxy  #10 (line in Coconut source)
from prelude.Pipes.Prelude import fromHandle  #11 (line in Coconut source)
from prelude.Pipes.Prelude import toHandle  #11 (line in Coconut source)
from prelude.Pipes.Safe import bracket  #12 (line in Coconut source)
from prelude.Pipes.Safe import liftBase  #12 (line in Coconut source)
from prelude.Pipes.Safe import mask_  #12 (line in Coconut source)
from prelude.Pipes.Safe import register  #12 (line in Coconut source)
import prelude.System.IO as IO  #13 (line in Coconut source)
from prelude.System.IO import Handle  #14 (line in Coconut source)
from prelude.System.IO import IOMode  #14 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def withFile(path: str, mode: IOMode, use: _coconut.typing.Callable[[Handle], T.Any]) -> T.Any:  #17 (line in Coconut source)
    """
    withFile :: MonadSafe m => FilePath -> IOMode -> (Handle -> m r) -> m r
    """  #20 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(liftIO(IO.openFile(path, mode)), _coconut_base_compose(IO.hClose, (liftIO, 0, False)), use)  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFile)  #17 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def withBinaryFile(path: str, mode: IOMode, use: _coconut.typing.Callable[[Handle], T.Any]) -> T.Any:  #24 (line in Coconut source)
    """
    withBinaryFile :: MonadSafe m => FilePath -> IOMode -> (Handle -> m r) -> m r
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(liftIO(IO.openBinaryFile(path, mode)), _coconut_base_compose(IO.hClose, (liftIO, 0, False)), use)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBinaryFile)  #24 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def openFile(path: str, mode: IOMode) -> T.Any:  #31 (line in Coconut source)
    """
    openFile :: MonadSafe m => FilePath -> IOMode -> m (ReleaseKey, Handle)
    -- it's closed at the end of the SafeT
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(allocate)(liftIO(IO.openFile(path, mode)), _coconut_base_compose(IO.hClose, (liftIO, 0, False)))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFile)  #31 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def openBinaryFile(path: str, mode: IOMode) -> T.Any:  #39 (line in Coconut source)
    """
    openBinaryFile :: MonadSafe m => FilePath -> IOMode -> m (ReleaseKey, Handle)
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(allocate)(liftIO(IO.openBinaryFile(path, mode)), _coconut_base_compose(IO.hClose, (liftIO, 0, False)))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryFile)  #39 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def readFile(path: str) -> Producer[str, Unit]:  #46 (line in Coconut source)
    """
    readFile :: MonadSafe m => FilePath -> Producer' String m ()
    -- a file's lines
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(asProxy)(withFile(path, IO.ReadMode(), fromHandle))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #46 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def writeFile(path: str) -> Consumer[str, T.Never]:  #54 (line in Coconut source)
    """
    writeFile :: MonadSafe m => FilePath -> Consumer' String m r
    -- writes lines to a file
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(asProxy)(withFile(path, IO.WriteMode(), toHandle))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def allocate(acquire: T.Any, free: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #62 (line in Coconut source)
    """
    allocate :: MonadSafe m => Base m a -> (a -> Base m ()) -> m (ReleaseKey, a)
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(  #66 (line in Coconut source)
        (bind)  #68 (line in Coconut source)
        (  #66 (line in Coconut source)
        liftBase(acquire),  #67 (line in Coconut source)
        (lambda x: (bind)(register(free(x)), (lambda key: pure((key, x)))))))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate)  #62 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def allocate_(acquire: T.Any, free: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    allocate_ :: MonadSafe m => Base m a -> (Base m ()) -> m ReleaseKey
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), allocate(acquire, const(free)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allocate_)  #72 (line in Coconut source)


__all__ = [  #79 (line in Coconut source)
    "withFile",  #80 (line in Coconut source)
    "withBinaryFile",  #81 (line in Coconut source)
    "openFile",  #82 (line in Coconut source)
    "openBinaryFile",  #83 (line in Coconut source)
    "readFile",  #84 (line in Coconut source)
    "writeFile",  #85 (line in Coconut source)
    "allocate",  #86 (line in Coconut source)
    "allocate_"]  #87 (line in Coconut source)
