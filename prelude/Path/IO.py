#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd3713406

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Path/IO.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Path.IO (the path-io package): System.Directory for Path's paths, with walks
through directories.

    @do
    async def sources(root: Path[Abs, Dir]) -> IO[T.List[Path[Abs, File]]]:
        _, files = await listDirRecur(root)
        return pure([file for file in files if str(file).endswith(".hs")])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import datetime as _datetime  #11 (line in Coconut source)
import os as _os  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.classes import liftIO  #15 (line in Coconut source)
from prelude.base.classes import mconcat  #15 (line in Coconut source)
from prelude.base.classes import pure  #15 (line in Coconut source)
from prelude.base.classes import seqM  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.foldable import mapM  #17 (line in Coconut source)
from prelude.base.foldable import mapM_  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.base.types import maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Control.Exception import bracket  #20 (line in Coconut source)
from prelude.Control.Exception import catchJust  #20 (line in Coconut source)
from prelude.Control.Exception import throw  #20 (line in Coconut source)
from prelude.Control.Exception import try_  #20 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #21 (line in Coconut source)
from prelude.Control.Monad.Extra import filterM  #22 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #23 (line in Coconut source)
from prelude.Path import Abs  #24 (line in Coconut source)
from prelude.Path import Dir  #24 (line in Coconut source)
from prelude.Path import File  #24 (line in Coconut source)
from prelude.Path import Path  #24 (line in Coconut source)
from prelude.Path import Rel  #24 (line in Coconut source)
from prelude.Path import SomeBase  #24 (line in Coconut source)
from prelude.Path import _abs_dir  #24 (line in Coconut source)
from prelude.Path import _abs_file  #24 (line in Coconut source)
from prelude.Path import _rel_dir  #24 (line in Coconut source)
from prelude.Path import _rel_file  #24 (line in Coconut source)
from prelude.Path import reldir  #24 (line in Coconut source)
from prelude.Path import _coconut_op_U3c_U2f_U3e  #37 (line in Coconut source)
import prelude.System.Directory as D  #38 (line in Coconut source)
import prelude.System.FilePath as F  #39 (line in Coconut source)
import prelude.System.IO as _IO  #40 (line in Coconut source)
import prelude.System.IO.Temp as Temp  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _sure(result: T.Any) -> T.Any:  #44 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, result)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sure)  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _plain(path: Path[T.Any, T.Any]) -> str:  #47 (line in Coconut source)
    return _coconut_tail_call_of(F.dropTrailingPathSeparator)(str(path))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _is_dir(path: Path[T.Any, T.Any]) -> bool:  #50 (line in Coconut source)
    if not path.path:  #51 (line in Coconut source)
        return True  #51 (line in Coconut source)
    return _coconut_tail_call_of(F.hasTrailingPathSeparator)(path.path)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_dir)  #50 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _absolute_like(path: Path[T.Any, T.Any], found: str) -> T.Any:  #55 (line in Coconut source)
    """An absolute path of the kind that another path is."""  #56 (line in Coconut source)
    return _coconut_tail_call_of(_sure)((_abs_dir if _is_dir(path) else _abs_file)(found))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_absolute_like)  #55 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _relative_like(path: Path[T.Any, T.Any], found: str) -> T.Any:  #60 (line in Coconut source)
    return _coconut_tail_call_of(_sure)((_rel_dir if _is_dir(path) else _rel_file)(found))  #61 (line in Coconut source)


# Directories:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relative_like)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def createDir(path: Path[T.Any, Dir]) -> IO[Unit]:  #67 (line in Coconut source)
    """createDir :: MonadIO m => Path b Dir -> m ()"""  #68 (line in Coconut source)
    return _coconut_tail_call_of(D.createDirectory)(_plain(path))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDir)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def createDirIfMissing(parents: bool, path: Path[T.Any, Dir]) -> IO[Unit]:  #72 (line in Coconut source)
    """createDirIfMissing :: MonadIO m => Bool -> Path b Dir -> m ()"""  #73 (line in Coconut source)
    return _coconut_tail_call_of(D.createDirectoryIfMissing)(parents, _plain(path))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirIfMissing)  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def ensureDir(path: Path[T.Any, Dir]) -> IO[Unit]:  #77 (line in Coconut source)
    """ensureDir :: MonadIO m => Path b Dir -> m () -- makes it, and those that it's in, if they aren't there"""  #78 (line in Coconut source)
    return _coconut_tail_call_of(createDirIfMissing)(True, path)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensureDir)  #77 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def removeDir(path: Path[T.Any, Dir]) -> IO[Unit]:  #82 (line in Coconut source)
    """removeDir :: MonadIO m => Path b Dir -> m () -- an empty one"""  #83 (line in Coconut source)
    return _coconut_tail_call_of(D.removeDirectory)(_plain(path))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDir)  #82 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def removeDirRecur(path: Path[T.Any, Dir]) -> IO[Unit]:  #87 (line in Coconut source)
    """removeDirRecur :: MonadIO m => Path b Dir -> m () -- with everything in it"""  #88 (line in Coconut source)
    return _coconut_tail_call_of(D.removeDirectoryRecursive)(_plain(path))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDirRecur)  #87 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def removePathForcibly(path: Path[T.Any, T.Any]) -> IO[Unit]:  #92 (line in Coconut source)
    """removePathForcibly :: MonadIO m => Path b t -> m ()"""  #93 (line in Coconut source)
    return _coconut_tail_call_of(D.removePathForcibly)(_plain(path))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removePathForcibly)  #92 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def renameDir(old: Path[T.Any, Dir], new: Path[T.Any, Dir]) -> IO[Unit]:  #97 (line in Coconut source)
    """renameDir :: MonadIO m => Path b0 Dir -> Path b1 Dir -> m ()"""  #98 (line in Coconut source)
    return _coconut_tail_call_of(D.renameDirectory)(_plain(old), _plain(new))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renameDir)  #97 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def renamePath(old: Path[T.Any, _coconut_typevar_K_0], new: Path[T.Any, _coconut_typevar_K_0]) -> IO[Unit]:  #102 (line in Coconut source)
    """renamePath :: MonadIO m => Path b0 t -> Path b1 t -> m ()"""  #103 (line in Coconut source)
    return _coconut_tail_call_of(D.renamePath)(_plain(old), _plain(new))  #104 (line in Coconut source)


# What's in them:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renamePath)  #102 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #109 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[T.List[Path[_coconut_typevar_B_0, Dir]], T.List[Path[_coconut_typevar_B_0, File]]])', type_params=(_coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[T.List[Path[_coconut_typevar_B_0, Dir]], T.List[Path[_coconut_typevar_B_0, File]]])', _coconut.globals(), None, None, (_coconut_typevar_B_0,))  #109 (line in Coconut source)



def _found_in(directory: str) -> _Found[Rel]:  #112 (line in Coconut source)
    names = sorted(_os.listdir(directory))  #113 (line in Coconut source)
    are_dirs = [_os.path.isdir(_os.path.join(directory, name)) for name in names]  #114 (line in Coconut source)
    return (  #115 (line in Coconut source)
        [_sure(_rel_dir(name)) for name, is_dir in zip(names, are_dirs) if is_dir],  #116 (line in Coconut source)
        [_sure(_rel_file(name)) for name, is_dir in zip(names, are_dirs) if not is_dir])  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found_in)  #112 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #121 (line in Coconut source)

def _within(directory: Path[_coconut_typevar_B_1, Dir], found: _Found[Rel]) -> _Found[_coconut_typevar_B_1]:  #121 (line in Coconut source)
    _coconut_where_dirs_0, _coconut_where_files_0 = found  #123 (line in Coconut source)


    return [(_coconut_op_U3c_U2f_U3e)(directory, d) for d in _coconut_where_dirs_0], [(_coconut_op_U3c_U2f_U3e)(directory, f) for f in _coconut_where_files_0]  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def listDirRel(path: Path[T.Any, Dir]) -> IO[_Found[Rel]]:  #126 (line in Coconut source)
    """listDirRel :: MonadIO m => Path b Dir -> m ([Path Rel Dir], [Path Rel File]) -- in order"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _found_in(str(path)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDirRel)  #126 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def listDir(path: Path[T.Any, Dir]) -> IO[_Found[Abs]]:  #131 (line in Coconut source)
    """listDir :: MonadIO m => Path b Dir -> m ([Path Abs Dir], [Path Abs File])"""  #132 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _within(_sure(_abs_dir(_os.path.abspath(path))), _found_in(str(path))))  #133 (line in Coconut source)


# Walks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDir)  #131 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #139 (line in Coconut source)
class _coconut_union_WalkAction(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_B_2]):  #139 (line in Coconut source)
    """data WalkAction b = WalkFinish | WalkExclude [Path b Dir] -- what a walk does after a directory"""  #140 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_WalkAction[_coconut.typing.Any]], ...]]'  #139 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_WalkAction[_coconut.typing.Any]]]'  #139 (line in Coconut source)
    else:  #139 (line in Coconut source)
        _coconut_union_variants = ('WalkFinish', 'WalkExclude')  #139 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_WalkAction = _coconut.class_named(_coconut_py_str('WalkAction'))(_coconut_union_WalkAction)  #139 (line in Coconut source)
class WalkFinish(_coconut_union_WalkAction[_coconut_typevar_B_2], _coconut.collections.namedtuple("WalkFinish", ()), _coconut.union_variant):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ()  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)

if TYPE_CHECKING:  #142 (line in Coconut source)
    class _coconut_data_fields_WalkExclude(_coconut.typing.Tuple['T.List[Path[_coconut_typevar_B_2, Dir]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_2]):  #142 (line in Coconut source)
        __match_args__ = ('excluded',)  #142 (line in Coconut source)
        def __new__(cls, excluded: 'T.List[Path[_coconut_typevar_B_2, Dir]]'):  #142 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def excluded(self) -> 'T.List[Path[_coconut_typevar_B_2, Dir]]':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    class _coconut_data_fields_WalkExclude(_coconut.NamedTuple("WalkExclude", [("excluded", 'T.List[Path[_coconut_typevar_B_2, Dir]]')]), _coconut.typing.Generic[_coconut_typevar_B_2]):  #142 (line in Coconut source)
        __slots__ = ()  #142 (line in Coconut source)
class WalkExclude(_coconut_union_WalkAction[_coconut_typevar_B_2], _coconut_data_fields_WalkExclude[_coconut_typevar_B_2], _coconut.union_variant):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('excluded',)  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        excluded: T.List[Path[_coconut_typevar_B_2, Dir]]  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (excluded,) = _coconut.data_field_getters(1)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('excluded',))  #142 (line in Coconut source)


#: a directory, what's in it, and what a walk does next
if TYPE_CHECKING:  #139 (line in Coconut source)
    WalkAction: _coconut.typing.TypeAlias = _coconut.typing.Union[WalkFinish[_coconut_typevar_B_2], WalkExclude[_coconut_typevar_B_2]]  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    _coconut_union_WalkAction.__union_variants__ = (WalkFinish, WalkExclude)  #139 (line in Coconut source)
    _coconut_union_WalkAction.__union__ = _coconut_union_WalkAction  #139 (line in Coconut source)
    WalkAction = _coconut_union_WalkAction  #139 (line in Coconut source)

if TYPE_CHECKING:  #146 (line in Coconut source)
    _Handler = _coconut.TypeAliasType("_Handler", '(_coconut.typing.Callable[[Path[T.Any, Dir], T.List[Path[T.Any, Dir]], T.List[Path[T.Any, File]]], T.Any])')  # type: _coconut.typing.TypeAlias  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    _Handler = _coconut_type_alias('_Handler', '(_coconut.typing.Callable[[Path[T.Any, Dir], T.List[Path[T.Any, Dir]], T.List[Path[T.Any, File]]], T.Any])', _coconut.globals())  #146 (line in Coconut source)



def _identity(directory: Path[T.Any, T.Any]) -> (_coconut.typing.Tuple[int, int]):  #151 (line in Coconut source)
    _coconut_where_stat_0 = _os.stat(directory)  #153 (line in Coconut source)


    return _coconut_where_stat_0.st_dev, _coconut_where_stat_0.st_ino  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #151 (line in Coconut source)


@do  #156 (line in Coconut source)
@_coconut_lazy_annotated  #157 (line in Coconut source)
async def _walk(  #157 (line in Coconut source)
    look: _coconut.typing.Callable[[Path[T.Any, Dir]], IO[_Found[T.Any]]],  #158 (line in Coconut source)
    full: _coconut.typing.Callable[[Path[T.Any, Dir]], Path[T.Any, Dir]],  #159 (line in Coconut source)
    inner: _coconut.typing.Callable[[Path[T.Any, Dir], Path[T.Any, Dir]], Path[T.Any, Dir]],  #160 (line in Coconut source)
    visit: _Handler,  #161 (line in Coconut source)
    pending: T.List[(_coconut.typing.Tuple[Path[T.Any, Dir], frozenset[(_coconut.typing.Tuple[int, int])]])],  #162 (line in Coconut source)
    outputs: T.Tuple[T.Any, ...]=()  #163 (line in Coconut source)
    ) -> T.Any:  #164 (line in Coconut source)
    """What visit gives for each directory (along with a WalkAction), leaving out the ones that they're inside of."""  #165 (line in Coconut source)
    _coconut_case_match_to_0 = pending  #166 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #167 (line in Coconut source)
    if TYPE_CHECKING:  #167 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #167 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #167 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #167 (line in Coconut source)
        _coconut_case_match_check_0 = True  #167 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #167 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #167 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #167 (line in Coconut source)
        return pure(outputs)  #168 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #169 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #169 (line in Coconut source)
            _coconut_match_set_name_directory = _coconut.unmatched  #169 (line in Coconut source)
            _coconut_match_set_name_above = _coconut.unmatched  #169 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #169 (line in Coconut source)
            directory = _coconut.unmatched  #169 (line in Coconut source)
            above = _coconut.unmatched  #169 (line in Coconut source)
            rest = _coconut.unmatched  #169 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #169 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_0) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_0) is not _coconut.list else _coconut_case_match_to_0  #169 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_0) >= 1:  #169 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #169 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #169 (line in Coconut source)
                    _coconut_match_set_name_directory = _coconut_match_temp_1[0]  #169 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_1[1]  #169 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0[1:]  #169 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_2  #169 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #169 (line in Coconut source)
        if _coconut_case_match_check_0:  #169 (line in Coconut source)
            directory = _coconut_match_set_name_directory  #169 (line in Coconut source)
            above = _coconut_match_set_name_above  #169 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #169 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #169 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(directory, above), *rest]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                assert pending is not None  #169 (line in Coconut source)
            this = await liftIO(IO(lambda: _identity(full(directory))))  #170 (line in Coconut source)
            if this in above:  #171 (line in Coconut source)
                return _walk(look, full, inner, visit, rest, outputs)  #172 (line in Coconut source)
            dirs, files = await liftIO(look(directory))  #173 (line in Coconut source)
            output, action = await visit(directory, dirs, files)  #174 (line in Coconut source)
            _coconut_case_match_to_1 = action  #175 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #176 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, WalkFinish):  #176 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is WalkFinish and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, WalkFinish, 'WalkFinish', 0)  #176 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #176 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #176 (line in Coconut source)
                return pure((*outputs, output))  #177 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #178 (line in Coconut source)
                if TYPE_CHECKING:  #178 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #178 (line in Coconut source)
                    _coconut_match_set_name_excluded = _coconut.unmatched  #178 (line in Coconut source)
                    excluded = _coconut.unmatched  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, WalkExclude):  #178 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is WalkExclude and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, WalkExclude, 'WalkExclude', 1)  #178 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_excluded = _coconut_match_temp_4[0]  #178 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #178 (line in Coconut source)
                if _coconut_case_match_check_1:  #178 (line in Coconut source)
                    excluded = _coconut_match_set_name_excluded  #178 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #178 (line in Coconut source)
                    next_ = [  #179 (line in Coconut source)
                        (inner(directory, d), above | {this})  #180 (line in Coconut source)
                        for d in dirs  #181 (line in Coconut source)
                        if d not in excluded]  #182 (line in Coconut source)
                    return _walk(  #184 (line in Coconut source)
                        look, full, inner, visit, next_ + rest, (*outputs, output))  #185 (line in Coconut source)


            if _coconut_case_match_check_1 is False:  #175 (line in Coconut source)
                if TYPE_CHECKING:  #175 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #175 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, WalkFinish) or _coconut.isinstance(_coconut_case_match_to_1, WalkExclude):  #175 (line in Coconut source)
                        _coconut.match_already_handled()  #175 (line in Coconut source)
                    else:  #175 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #175 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #175 (line in Coconut source)
                    assert not _coconut.isinstance(action, (WalkFinish, WalkExclude))  #175 (line in Coconut source)


@do  #189 (line in Coconut source)
@_coconut_lazy_annotated  #190 (line in Coconut source)
async def _walk_abs(visit: _Handler, path: Path[T.Any, Dir]) -> T.Any:  #190 (line in Coconut source)
    top = await liftIO(makeAbsolute(path))  #191 (line in Coconut source)
    return _walk(listDir, ident, lambda _, d: d, visit, [(top, frozenset()),])  #192 (line in Coconut source)



@do  #195 (line in Coconut source)
@_coconut_lazy_annotated  #196 (line in Coconut source)
async def _walk_rel(visit: _Handler, path: Path[T.Any, Dir]) -> T.Any:  #196 (line in Coconut source)
    top = await liftIO(makeAbsolute(path))  #197 (line in Coconut source)
    return _walk(  #198 (line in Coconut source)
        lambda d: listDirRel((_coconut_op_U3c_U2f_U3e)(top, d)),  #199 (line in Coconut source)
        (_coconut_partial(_coconut_op_U3c_U2f_U3e, top)),  #200 (line in Coconut source)
        (_coconut_op_U3c_U2f_U3e),  #201 (line in Coconut source)
        visit,  #202 (line in Coconut source)
        [(reldir("."), frozenset()),])  #203 (line in Coconut source)



def _silent(handler: _Handler) -> _Handler:  #207 (line in Coconut source)
    return lambda *found: (fmap)(  #207 (line in Coconut source)
        lambda action: ((), action),  #208 (line in Coconut source)
        handler(*found))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_silent)  #207 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def walkDir(  #212 (line in Coconut source)
    handler: _coconut.typing.Callable[[Path[Abs, Dir], T.List[Path[Abs, Dir]], T.List[Path[Abs, File]]], T.Any],  #213 (line in Coconut source)
    path: Path[T.Any, Dir]  #214 (line in Coconut source)
    ) -> T.Any:  #215 (line in Coconut source)
    """
    walkDir :: MonadIO m => (Path Abs Dir -> [Path Abs Dir] -> [Path Abs File] -> m (WalkAction Abs)) ->
        Path b Dir -> m ()
    -- a directory before those in it, following links, except to a
    --  directory that one is in
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _walk_abs(_silent(handler), path))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walkDir)  #212 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def walkDirRel(  #225 (line in Coconut source)
    handler: _coconut.typing.Callable[[Path[Rel, Dir], T.List[Path[Rel, Dir]], T.List[Path[Rel, File]]], T.Any],  #226 (line in Coconut source)
    path: Path[T.Any, Dir]  #227 (line in Coconut source)
    ) -> T.Any:  #228 (line in Coconut source)
    """
    walkDirRel :: MonadIO m => (Path Rel Dir -> [Path Rel Dir] -> [Path Rel File] -> m (WalkAction Rel)) ->
        Path b Dir -> m ()
    -- the first path is from where the walk started, and the others are from the first
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _walk_rel(_silent(handler), path))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walkDirRel)  #225 (line in Coconut source)


def _writing(handler: Maybe[_Handler], writer: _Handler) -> _Handler:  #237 (line in Coconut source)
    @do  #238 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #239 (line in Coconut source)
    async def visit(*found: T.Any) -> T.Any:  #239 (line in Coconut source)
        output = await writer(*found)  #240 (line in Coconut source)
        _coconut_case_match_to_2 = handler  #241 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #242 (line in Coconut source)
            _coconut_match_set_name_decide = _coconut.unmatched  #242 (line in Coconut source)
            decide = _coconut.unmatched  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #242 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #242 (line in Coconut source)
                _coconut_match_set_name_decide = _coconut_match_temp_5[0]  #242 (line in Coconut source)
                _coconut_case_match_check_2 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_2:  #242 (line in Coconut source)
            decide = _coconut_match_set_name_decide  #242 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #242 (line in Coconut source)
            return (fmap)(lambda action: (output, action), decide(*found))  #243 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #244 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #244 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #244 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #244 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #244 (line in Coconut source)
                return pure((output, WalkExclude([])))  #245 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #241 (line in Coconut source)
            if TYPE_CHECKING:  #241 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #241 (line in Coconut source)
                    _coconut.match_already_handled()  #241 (line in Coconut source)
                else:  #241 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #241 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #241 (line in Coconut source)
                assert not _coconut.isinstance(handler, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #241 (line in Coconut source)


    return visit  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_writing)  #237 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def walkDirAccum(  #250 (line in Coconut source)
    handler: Maybe[_Handler],  #251 (line in Coconut source)
    writer: _Handler,  #252 (line in Coconut source)
    path: Path[T.Any, Dir]  #253 (line in Coconut source)
    ) -> T.Any:  #254 (line in Coconut source)
    """
    walkDirAccum :: (MonadIO m, Monoid o) =>
        Maybe (Path Abs Dir -> [Path Abs Dir] -> [Path Abs File] -> m (WalkAction Abs)) ->
        (Path Abs Dir -> [Path Abs Dir] -> [Path Abs File] -> m o) -> Path b Dir -> m o
    -- puts together what the writer gives for each directory
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(mconcat, _walk_abs(_writing(handler, writer), path))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walkDirAccum)  #250 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def walkDirAccumRel(  #264 (line in Coconut source)
    handler: Maybe[_Handler],  #265 (line in Coconut source)
    writer: _Handler,  #266 (line in Coconut source)
    path: Path[T.Any, Dir]  #267 (line in Coconut source)
    ) -> T.Any:  #268 (line in Coconut source)
    """
    walkDirAccumRel :: (MonadIO m, Monoid o) =>
        Maybe (Path Rel Dir -> [Path Rel Dir] -> [Path Rel File] -> m (WalkAction Rel)) ->
        (Path Rel Dir -> [Path Rel Dir] -> [Path Rel File] -> m o) -> Path b Dir -> m o
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(mconcat, _walk_rel(_writing(handler, writer), path))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walkDirAccumRel)  #264 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #277 (line in Coconut source)

def _joined(found: _coconut.typing.Sequence[_Found[_coconut_typevar_B_3]]) -> _Found[_coconut_typevar_B_3]:  #277 (line in Coconut source)
    return [d for dirs, _ in found for d in dirs], [f for _, files in found for f in files]  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #277 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def _except_links(  #281 (line in Coconut source)
    directory: Path[T.Any, Dir],  #282 (line in Coconut source)
    dirs: T.List[Path[T.Any, Dir]]  #283 (line in Coconut source)
    ) -> IO[WalkAction[T.Any]]:  #284 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: WalkExclude([d for d in dirs if _os.path.islink(_plain((_coconut_op_U3c_U2f_U3e)(directory, d)))]))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_except_links)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def listDirRecur(path: Path[T.Any, Dir]) -> IO[_Found[Abs]]:  #288 (line in Coconut source)
    """
    listDirRecur :: MonadIO m => Path b Dir -> m ([Path Abs Dir], [Path Abs File])
    -- what's in it, and in the directories in it, but not in links to directories
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: ()).__bind__(lambda _: _walk_abs(  #293 (line in Coconut source)
        lambda _, dirs, files: _except_links(Path(""), dirs).__fmap__(  #294 (line in Coconut source)
            lambda action: ((dirs, files), action)),  #295 (line in Coconut source)
        path  #297 (line in Coconut source)
        )).__fmap__)(_joined)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDirRecur)  #288 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def listDirRecurRel(path: Path[T.Any, Dir]) -> IO[_Found[Rel]]:  #301 (line in Coconut source)
    """listDirRecurRel :: MonadIO m => Path b Dir -> m ([Path Rel Dir], [Path Rel File])"""  #302 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: ()).__bind__(lambda _: _walk_rel(  #303 (line in Coconut source)
        lambda at, dirs, files: _except_links((_coconut_op_U3c_U2f_U3e)(path, at), dirs).__fmap__(  #304 (line in Coconut source)
            lambda action: (_within(at, (dirs, files)), action)),  #305 (line in Coconut source)
        path  #307 (line in Coconut source)
        )).__fmap__)(_joined)  #308 (line in Coconut source)


# Copying:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDirRecurRel)  #301 (line in Coconut source)


def _copy_link(source: str, target: str) -> (_coconut.typing.Tuple[()]):  #314 (line in Coconut source)
    return (_os.symlink(  #315 (line in Coconut source)
            _os.readlink(source), target, target_is_directory=_os.path.isdir(source)  #316 (line in Coconut source)
        ) or ())  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_link)  #314 (line in Coconut source)


@do  #321 (line in Coconut source)
@_coconut_lazy_annotated  #322 (line in Coconut source)
async def _copy_recursively(  #322 (line in Coconut source)
    keep_permissions: bool,  #323 (line in Coconut source)
    source: Path[T.Any, Dir],  #324 (line in Coconut source)
    target: Path[T.Any, Dir]  #325 (line in Coconut source)
    ) -> IO[Unit]:  #326 (line in Coconut source)
    dirs, files = await listDirRecurRel(source)  #327 (line in Coconut source)
    await ensureDir(target)  #328 (line in Coconut source)
    await mapM_(lambda d: _copy_dir((_coconut_op_U3c_U2f_U3e)(source, d), (_coconut_op_U3c_U2f_U3e)(target, d)), dirs)  #329 (line in Coconut source)
    await mapM_(lambda f: _copy_file((_coconut_op_U3c_U2f_U3e)(source, f), (_coconut_op_U3c_U2f_U3e)(target, f)), files)  #330 (line in Coconut source)
    return mapM_(  #331 (line in Coconut source)
        lambda d: _ignoring(copyPermissions((_coconut_op_U3c_U2f_U3e)(source, d), (_coconut_op_U3c_U2f_U3e)(target, d))), [reldir("."), *dirs]  #332 (line in Coconut source)
        ) if keep_permissions else pure(())  #333 (line in Coconut source)



@_coconut_tco  #336 (line in Coconut source)
def _ignoring(action: IO[Unit]) -> IO[Unit]:  #336 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), try_(action, OSError))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignoring)  #336 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _copy_dir(source: Path[T.Any, Dir], target: Path[T.Any, Dir]) -> IO[Unit]:  #339 (line in Coconut source)
    return _coconut_tail_call_of(isSymlink(source).__bind__)(  #340 (line in Coconut source)
        lambda is_link: IO(  #341 (line in Coconut source)
            lambda: _copy_link(_plain(source), _plain(target))  #342 (line in Coconut source)
        ) if is_link else ensureDir(target))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_dir)  #339 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def _copy_file(source: Path[T.Any, File], target: Path[T.Any, File]) -> IO[Unit]:  #347 (line in Coconut source)
    return _coconut_tail_call_of(isSymlink(source).__bind__)(  #348 (line in Coconut source)
        lambda is_link: IO(  #349 (line in Coconut source)
            lambda: _copy_link(str(source), str(target))  #350 (line in Coconut source)
        ) if is_link else copyFile(source, target))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_file)  #347 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def copyDirRecur(source: Path[T.Any, Dir], target: Path[T.Any, Dir]) -> IO[Unit]:  #355 (line in Coconut source)
    """
    copyDirRecur :: MonadIO m => Path b0 Dir -> Path b1 Dir -> m ()
    -- copies links as links, and directories' permissions too
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(_copy_recursively)(True, source, target)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyDirRecur)  #355 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def copyDirRecur_(source: Path[T.Any, Dir], target: Path[T.Any, Dir]) -> IO[Unit]:  #363 (line in Coconut source)
    """copyDirRecur' :: MonadIO m => Path b0 Dir -> Path b1 Dir -> m () -- without directories' permissions"""  #364 (line in Coconut source)
    return _coconut_tail_call_of(_copy_recursively)(False, source, target)  #365 (line in Coconut source)


# Places:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyDirRecur_)  #363 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _abs_dir_of(found: IO[str]) -> IO[Path[Abs, Dir]]:  #371 (line in Coconut source)
    return _coconut_tail_call_of(found.__fmap__)(_coconut_base_compose(  #371 (line in Coconut source)
        _abs_dir, (_sure, 0, False)))  #372 (line in Coconut source)


#: getCurrentDir :: MonadIO m => m (Path Abs Dir)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abs_dir_of)  #371 (line in Coconut source)


getCurrentDir: IO[Path[Abs, Dir]] = _abs_dir_of(D.getCurrentDirectory)  #377 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #377 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def setCurrentDir(path: Path[T.Any, Dir]) -> IO[Unit]:  #380 (line in Coconut source)
    """setCurrentDir :: MonadIO m => Path b Dir -> m ()"""  #381 (line in Coconut source)
    return _coconut_tail_call_of(D.setCurrentDirectory)(_plain(path))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCurrentDir)  #380 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def withCurrentDir(path: Path[T.Any, Dir], action: T.Any) -> T.Any:  #385 (line in Coconut source)
    """withCurrentDir :: (MonadIO m, MonadMask m) => Path b Dir -> m a -> m a"""  #386 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #387 (line in Coconut source)
        liftIO(getCurrentDir),  #388 (line in Coconut source)
        lambda before: liftIO(setCurrentDir(before)),  #389 (line in Coconut source)
        lambda _: (seqM)(liftIO(setCurrentDir(path)), action))  #390 (line in Coconut source)


#: getHomeDir :: MonadIO m => m (Path Abs Dir)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCurrentDir)  #385 (line in Coconut source)


getHomeDir: IO[Path[Abs, Dir]] = _abs_dir_of(D.getHomeDirectory)  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)

#: getUserDocsDir :: MonadIO m => m (Path Abs Dir)
getUserDocsDir: IO[Path[Abs, Dir]] = _abs_dir_of(D.getUserDocumentsDirectory)  #398 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #398 (line in Coconut source)

#: getTempDir :: MonadIO m => m (Path Abs Dir)
getTempDir: IO[Path[Abs, Dir]] = _abs_dir_of(  #401 (line in Coconut source)
    (bind)(D.getTemporaryDirectory, D.canonicalizePath))  #402 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #401 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def getAppUserDataDir(app: str) -> IO[Path[Abs, Dir]]:  #406 (line in Coconut source)
    """getAppUserDataDir :: MonadIO m => String -> m (Path Abs Dir)"""  #407 (line in Coconut source)
    return _coconut_tail_call_of(_abs_dir_of)(D.getAppUserDataDirectory(app))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAppUserDataDir)  #406 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def getXdgDir(  #411 (line in Coconut source)
    kind: D.XdgDirectory,  #412 (line in Coconut source)
    suffix: Maybe[Path[Rel, Dir]]=nothing  #413 (line in Coconut source)
    ) -> IO[Path[Abs, Dir]]:  #414 (line in Coconut source)
    """getXdgDir :: MonadIO m => XdgDirectory -> Maybe (Path Rel Dir) -> m (Path Abs Dir)"""  #415 (line in Coconut source)
    return _coconut_tail_call_of(_abs_dir_of)(D.getXdgDirectory(kind, maybe("", str, suffix)))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getXdgDir)  #411 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def getXdgDirList(kind: D.XdgDirectoryList) -> IO[T.List[Path[Abs, Dir]]]:  #419 (line in Coconut source)
    """getXdgDirList :: MonadIO m => XdgDirectoryList -> m [Path Abs Dir]"""  #420 (line in Coconut source)
    return _coconut_tail_call_of(D.getXdgDirectoryList(kind).__fmap__)(  #421 (line in Coconut source)
        lambda found: [_sure(_abs_dir(path)) for path in found])  #422 (line in Coconut source)


# Any path:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getXdgDirList)  #419 (line in Coconut source)


def _some(path: _coconut.typing.Union[Path[T.Any, T.Any], SomeBase[T.Any]]) -> Path[T.Any, T.Any]:  #429 (line in Coconut source)
    return path if (isinstance)(path, Path) else path.path  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #429 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #433 (line in Coconut source)

@_coconut_tco  #434 (line in Coconut source)
def canonicalizePath(path: _coconut.typing.Union[Path[T.Any, _coconut_typevar_K_1], SomeBase[_coconut_typevar_K_1]]) -> IO[Path[Abs, _coconut_typevar_K_1]]:  #433 (line in Coconut source)
    """canonicalizePath :: (AnyPath path, MonadIO m) => path -> m (AbsPath path) -- following links"""  #434 (line in Coconut source)
    return _coconut_tail_call_of(D.canonicalizePath(str(path)).__fmap__)(_coconut_partial(_absolute_like, _some(path)))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizePath)  #433 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def makeAbsolute(path: _coconut.typing.Union[Path[T.Any, _coconut_typevar_K_2], SomeBase[_coconut_typevar_K_2]]) -> IO[Path[Abs, _coconut_typevar_K_2]]:  #438 (line in Coconut source)
    """makeAbsolute :: (AnyPath path, MonadIO m) => path -> m (AbsPath path)"""  #439 (line in Coconut source)
    return _coconut_tail_call_of(D.makeAbsolute(str(path)).__fmap__)(_coconut_partial(_absolute_like, _some(path)))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAbsolute)  #438 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def makeRelative(  #443 (line in Coconut source)
    directory: Path[Abs, Dir],  #444 (line in Coconut source)
    path: _coconut.typing.Union[Path[T.Any, T.Any], SomeBase[T.Any]]  #445 (line in Coconut source)
    ) -> T.Any:  #446 (line in Coconut source)
    """makeRelative :: (AnyPath path, MonadThrow m) => Path Abs Dir -> path -> m (RelPath path)"""  #447 (line in Coconut source)
    _coconut_where_relative_0 = F.makeRelative(str(directory), str(path))  #453 (line in Coconut source)


    if _is_dir(_some(path)):  #450 (line in Coconut source)
        return _coconut_tail_call_of(either)(throwM, pure, _rel_dir(_coconut_where_relative_0))  #449 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, _rel_file(_coconut_where_relative_0))  #451 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelative)  #443 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #456 (line in Coconut source)

@_coconut_tco  #457 (line in Coconut source)
def makeRelativeToCurrentDir(path: _coconut.typing.Union[Path[T.Any, _coconut_typevar_K_3], SomeBase[_coconut_typevar_K_3]]) -> IO[Path[Rel, _coconut_typevar_K_3]]:  #456 (line in Coconut source)
    """makeRelativeToCurrentDir :: (AnyPath path, MonadIO m) => path -> m (RelPath path)"""  #457 (line in Coconut source)
    return _coconut_tail_call_of(getCurrentDir.__bind__)(lambda here: makeRelative(here, path))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelativeToCurrentDir)  #456 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def _resolved(directory: Path[Abs, Dir], path: str) -> IO[str]:  #461 (line in Coconut source)
    return _coconut_tail_call_of(D.canonicalizePath)(  #461 (line in Coconut source)
        F.combine(str(directory), path))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #461 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def resolveFile(directory: Path[Abs, Dir], path: str) -> IO[Path[Abs, File]]:  #466 (line in Coconut source)
    """resolveFile :: MonadIO m => Path Abs Dir -> FilePath -> m (Path Abs File) -- any path, even with .. in it"""  #467 (line in Coconut source)
    return _coconut_tail_call_of(_resolved(directory, path).__fmap__)(_coconut_base_compose(_abs_file, (_sure, 0, False)))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveFile)  #466 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def resolveFile_(path: str) -> IO[Path[Abs, File]]:  #471 (line in Coconut source)
    """resolveFile' :: MonadIO m => FilePath -> m (Path Abs File) -- from the current directory"""  #472 (line in Coconut source)
    return _coconut_tail_call_of(getCurrentDir.__bind__)(_coconut_complex_partial(resolveFile, {1: path}, 2, ()))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveFile_)  #471 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def resolveDir(directory: Path[Abs, Dir], path: str) -> IO[Path[Abs, Dir]]:  #476 (line in Coconut source)
    """resolveDir :: MonadIO m => Path Abs Dir -> FilePath -> m (Path Abs Dir)"""  #477 (line in Coconut source)
    return _coconut_tail_call_of(_abs_dir_of)(_resolved(directory, path))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveDir)  #476 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def resolveDir_(path: str) -> IO[Path[Abs, Dir]]:  #481 (line in Coconut source)
    """resolveDir' :: MonadIO m => FilePath -> m (Path Abs Dir)"""  #482 (line in Coconut source)
    return _coconut_tail_call_of(getCurrentDir.__bind__)(_coconut_complex_partial(resolveDir, {1: path}, 2, ()))  #483 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveDir_)  #481 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def removeFile(path: Path[T.Any, File]) -> IO[Unit]:  #489 (line in Coconut source)
    """removeFile :: MonadIO m => Path b File -> m ()"""  #490 (line in Coconut source)
    return _coconut_tail_call_of(D.removeFile)(str(path))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeFile)  #489 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def renameFile(old: Path[T.Any, File], new: Path[T.Any, File]) -> IO[Unit]:  #494 (line in Coconut source)
    """renameFile :: MonadIO m => Path b0 File -> Path b1 File -> m ()"""  #495 (line in Coconut source)
    return _coconut_tail_call_of(D.renameFile)(str(old), str(new))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renameFile)  #494 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def copyFile(source: Path[T.Any, File], target: Path[T.Any, File]) -> IO[Unit]:  #499 (line in Coconut source)
    """copyFile :: MonadIO m => Path b0 File -> Path b1 File -> m ()"""  #500 (line in Coconut source)
    return _coconut_tail_call_of(D.copyFile)(str(source), str(target))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyFile)  #499 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def getFileSize(path: Path[T.Any, File]) -> IO[int]:  #504 (line in Coconut source)
    """getFileSize :: MonadIO m => Path b File -> m Integer"""  #505 (line in Coconut source)
    return _coconut_tail_call_of(D.getFileSize)(str(path))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFileSize)  #504 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def findExecutable(name: Path[Rel, File]) -> IO[Maybe[Path[Abs, File]]]:  #509 (line in Coconut source)
    """findExecutable :: MonadIO m => Path Rel File -> m (Maybe (Path Abs File))"""  #510 (line in Coconut source)
    return _coconut_tail_call_of(D.findExecutable(str(name)).__fmap__)(lambda found: found.__fmap__(_coconut_base_compose(_abs_file, (_sure, 0, False))))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutable)  #509 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def findFilesWith(  #514 (line in Coconut source)
    p: _coconut.typing.Callable[[Path[Abs, File]], IO[bool]],  #515 (line in Coconut source)
    directories: _coconut.typing.Iterable[Path[T.Any, Dir]],  #516 (line in Coconut source)
    file: Path[Rel, File]  #517 (line in Coconut source)
    ) -> IO[T.List[Path[Abs, File]]]:  #518 (line in Coconut source)
    """
    findFilesWith :: MonadIO m => (Path Abs File -> m Bool) -> [Path b Dir] -> Path Rel File -> m [Path Abs File]
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(mapM(makeAbsolute, list(directories)).__bind__)(lambda found: filterM(  #522 (line in Coconut source)
        lambda path: doesFileExist(path).__bind__(  #523 (line in Coconut source)
            lambda exists: p(path) if exists else pure(False)),  #524 (line in Coconut source)
        [(_coconut_op_U3c_U2f_U3e)(d, file) for d in found]))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFilesWith)  #514 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def findFiles(  #530 (line in Coconut source)
    directories: _coconut.typing.Iterable[Path[T.Any, Dir]],  #531 (line in Coconut source)
    file: Path[Rel, File]  #532 (line in Coconut source)
    ) -> IO[T.List[Path[Abs, File]]]:  #533 (line in Coconut source)
    """findFiles :: MonadIO m => [Path b Dir] -> Path Rel File -> m [Path Abs File]"""  #534 (line in Coconut source)
    return _coconut_tail_call_of(findFilesWith)(lambda _: pure(True), directories, file)  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFiles)  #530 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def findFile(  #538 (line in Coconut source)
    directories: _coconut.typing.Iterable[Path[T.Any, Dir]],  #539 (line in Coconut source)
    file: Path[Rel, File]  #540 (line in Coconut source)
    ) -> IO[Maybe[Path[Abs, File]]]:  #541 (line in Coconut source)
    """findFile :: MonadIO m => [Path b Dir] -> Path Rel File -> m (Maybe (Path Abs File)) -- in the first that has it"""  #542 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #543 (line in Coconut source)
        lambda: (listToMaybe)(  #547 (line in Coconut source)
        _coconut_iter_getitem(((filter)(lambda path: unIO(doesFileExist(path)),  #545 (line in Coconut source)
        (map)(lambda directory: (_coconut_op_U3c_U2f_U3e)(unIO(makeAbsolute(directory)), file),  #544 (line in Coconut source)
        directories))), (_coconut.slice(None, 1)))))  #543 (line in Coconut source)


# Links:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFile)  #538 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def createFileLink(target: Path[T.Any, File], link: Path[T.Any, File]) -> IO[Unit]:  #554 (line in Coconut source)
    """createFileLink :: MonadIO m => Path b0 File -> Path b1 File -> m ()"""  #555 (line in Coconut source)
    return _coconut_tail_call_of(D.createFileLink)(str(target), str(link))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createFileLink)  #554 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def createDirLink(target: Path[T.Any, Dir], link: Path[T.Any, Dir]) -> IO[Unit]:  #559 (line in Coconut source)
    """createDirLink :: MonadIO m => Path b0 Dir -> Path b1 Dir -> m ()"""  #560 (line in Coconut source)
    return _coconut_tail_call_of(D.createDirectoryLink)(str(target), _plain(link))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirLink)  #559 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def removeDirLink(link: Path[T.Any, Dir]) -> IO[Unit]:  #564 (line in Coconut source)
    """removeDirLink :: MonadIO m => Path b Dir -> m ()"""  #565 (line in Coconut source)
    return _coconut_tail_call_of(D.removeDirectoryLink)(_plain(link))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDirLink)  #564 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def getSymlinkTarget(link: Path[T.Any, T.Any]) -> IO[str]:  #569 (line in Coconut source)
    """getSymlinkTarget :: MonadIO m => Path b t -> m FilePath -- which may be from the directory that the link is in"""  #570 (line in Coconut source)
    return _coconut_tail_call_of(D.getSymbolicLinkTarget)(_plain(link))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSymlinkTarget)  #569 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def isSymlink(path: Path[T.Any, T.Any]) -> IO[bool]:  #574 (line in Coconut source)
    """isSymlink :: MonadIO m => Path b t -> m Bool"""  #575 (line in Coconut source)
    return _coconut_tail_call_of(D.pathIsSymbolicLink)(_plain(path))  #576 (line in Coconut source)


# Temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSymlink)  #574 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def withTempFile(  #582 (line in Coconut source)
    directory: Path[T.Any, Dir],  #583 (line in Coconut source)
    template: str,  #584 (line in Coconut source)
    use: _coconut.typing.Callable[[Path[Abs, File], _IO.Handle], T.Any]  #585 (line in Coconut source)
    ) -> T.Any:  #586 (line in Coconut source)
    """
    withTempFile :: (MonadIO m, MonadMask m) => Path b Dir -> String -> (Path Abs File -> Handle -> m a) -> m a
    -- a file that's gone after it's used
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(makeAbsolute(directory)), (lambda here: Temp.withTempFile(  #591 (line in Coconut source)
        str(here), template, lambda path, handle: use(_sure(_abs_file(path)), handle))))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempFile)  #582 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def withTempDir(  #596 (line in Coconut source)
    directory: Path[T.Any, Dir],  #597 (line in Coconut source)
    template: str,  #598 (line in Coconut source)
    use: _coconut.typing.Callable[[Path[Abs, Dir]], T.Any]  #599 (line in Coconut source)
    ) -> T.Any:  #600 (line in Coconut source)
    """withTempDir :: (MonadIO m, MonadMask m) => Path b Dir -> String -> (Path Abs Dir -> m a) -> m a"""  #601 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(makeAbsolute(directory)), (lambda here: Temp.withTempDirectory(  #602 (line in Coconut source)
        str(here), template, _coconut_base_compose(_abs_dir, (_sure, 0, False), (use, 0, False)))))  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempDir)  #596 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def withSystemTempFile(  #607 (line in Coconut source)
    template: str,  #608 (line in Coconut source)
    use: _coconut.typing.Callable[[Path[Abs, File], _IO.Handle], T.Any]  #609 (line in Coconut source)
    ) -> T.Any:  #610 (line in Coconut source)
    """withSystemTempFile :: (MonadIO m, MonadMask m) => String -> (Path Abs File -> Handle -> m a) -> m a"""  #611 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(getTempDir), (lambda directory: withTempFile(directory, template, use)))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemTempFile)  #607 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def withSystemTempDir(template: str, use: _coconut.typing.Callable[[Path[Abs, Dir]], T.Any]) -> T.Any:  #615 (line in Coconut source)
    """withSystemTempDir :: (MonadIO m, MonadMask m) => String -> (Path Abs Dir -> m a) -> m a"""  #616 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(getTempDir), (lambda directory: withTempDir(directory, template, use)))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemTempDir)  #615 (line in Coconut source)


def _opened(found: (_coconut.typing.Tuple[str, _IO.Handle])) -> (_coconut.typing.Tuple[Path[Abs, File], _IO.Handle]):  #620 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_handle_0 = found  #622 (line in Coconut source)


    return _sure(_abs_file(_coconut_where_path_0)), _coconut_where_handle_0  #621 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #620 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def openTempFile(  #625 (line in Coconut source)
    directory: Path[T.Any, Dir],  #626 (line in Coconut source)
    template: str  #627 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Path[Abs, File], _IO.Handle])]:  #628 (line in Coconut source)
    """openTempFile :: MonadIO m => Path b Dir -> String -> m (Path Abs File, Handle) -- which nothing removes"""  #629 (line in Coconut source)
    return _coconut_tail_call_of(makeAbsolute(directory)  #630 (line in Coconut source)
        .__bind__(lambda here: _IO.openTempFile(str(here), template))  #632 (line in Coconut source)
        .__fmap__)(_opened)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTempFile)  #625 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def openBinaryTempFile(  #637 (line in Coconut source)
    directory: Path[T.Any, Dir],  #638 (line in Coconut source)
    template: str  #639 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Path[Abs, File], _IO.Handle])]:  #640 (line in Coconut source)
    """openBinaryTempFile :: MonadIO m => Path b Dir -> String -> m (Path Abs File, Handle)"""  #641 (line in Coconut source)
    return _coconut_tail_call_of(makeAbsolute(directory)  #642 (line in Coconut source)
        .__bind__(lambda here: _IO.openBinaryTempFile(str(here), template))  #644 (line in Coconut source)
        .__fmap__)(_opened)  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryTempFile)  #637 (line in Coconut source)


@_coconut_tco  #649 (line in Coconut source)
def createTempDir(directory: Path[T.Any, Dir], template: str) -> IO[Path[Abs, Dir]]:  #649 (line in Coconut source)
    """createTempDir :: MonadIO m => Path b Dir -> String -> m (Path Abs Dir)"""  #650 (line in Coconut source)
    return _coconut_tail_call_of(makeAbsolute(directory).__bind__)(  #651 (line in Coconut source)
        lambda here: _abs_dir_of(Temp.createTempDirectory(str(here), template)))  #652 (line in Coconut source)


# Questions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTempDir)  #649 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def doesPathExist(path: Path[T.Any, T.Any]) -> IO[bool]:  #659 (line in Coconut source)
    """doesPathExist :: MonadIO m => Path b t -> m Bool"""  #660 (line in Coconut source)
    return _coconut_tail_call_of(D.doesPathExist)(_plain(path))  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesPathExist)  #659 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def doesFileExist(path: Path[T.Any, File]) -> IO[bool]:  #664 (line in Coconut source)
    """doesFileExist :: MonadIO m => Path b File -> m Bool"""  #665 (line in Coconut source)
    return _coconut_tail_call_of(D.doesFileExist)(str(path))  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesFileExist)  #664 (line in Coconut source)


@_coconut_tco  #669 (line in Coconut source)
def doesDirExist(path: Path[T.Any, Dir]) -> IO[bool]:  #669 (line in Coconut source)
    """doesDirExist :: MonadIO m => Path b Dir -> m Bool"""  #670 (line in Coconut source)
    return _coconut_tail_call_of(D.doesDirectoryExist)(_plain(path))  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesDirExist)  #669 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def isLocationOccupied(path: Path[T.Any, T.Any]) -> IO[bool]:  #674 (line in Coconut source)
    """isLocationOccupied :: MonadIO m => Path b t -> m Bool -- by a file or a directory, whichever the path is of"""  #675 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.exists(_plain(path)))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLocationOccupied)  #674 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def forgivingAbsence(action: T.Any) -> T.Any:  #679 (line in Coconut source)
    """forgivingAbsence :: (MonadIO m, MonadCatch m) => m a -> m (Maybe a) -- Nothing if something doesn't exist"""  #680 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(  #681 (line in Coconut source)
        lambda err: Just(()) if (_coconut.isinstance)(err, FileNotFoundError) else nothing,  #682 (line in Coconut source)
        (fmap)(Just, action),  #683 (line in Coconut source)
        lambda _: pure(nothing))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forgivingAbsence)  #679 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def ignoringAbsence(action: T.Any) -> T.Any:  #688 (line in Coconut source)
    """ignoringAbsence :: (MonadIO m, MonadCatch m) => m a -> m ()"""  #689 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), forgivingAbsence(action))  #690 (line in Coconut source)


# Permissions and times:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoringAbsence)  #688 (line in Coconut source)


@_coconut_tco  #696 (line in Coconut source)
def getPermissions(path: Path[T.Any, T.Any]) -> IO[D.Permissions]:  #696 (line in Coconut source)
    """getPermissions :: MonadIO m => Path b t -> m Permissions"""  #697 (line in Coconut source)
    return _coconut_tail_call_of(D.getPermissions)(_plain(path))  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPermissions)  #696 (line in Coconut source)


@_coconut_tco  #701 (line in Coconut source)
def setPermissions(path: Path[T.Any, T.Any], permissions: D.Permissions) -> IO[Unit]:  #701 (line in Coconut source)
    """setPermissions :: MonadIO m => Path b t -> Permissions -> m ()"""  #702 (line in Coconut source)
    return _coconut_tail_call_of(D.setPermissions)(_plain(path), permissions)  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPermissions)  #701 (line in Coconut source)


@_coconut_tco  #706 (line in Coconut source)
def copyPermissions(source: Path[T.Any, T.Any], target: Path[T.Any, T.Any]) -> IO[Unit]:  #706 (line in Coconut source)
    """copyPermissions :: MonadIO m => Path b0 t0 -> Path b1 t1 -> m ()"""  #707 (line in Coconut source)
    return _coconut_tail_call_of(D.copyPermissions)(_plain(source), _plain(target))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyPermissions)  #706 (line in Coconut source)


@_coconut_tco  #711 (line in Coconut source)
def getAccessTime(path: Path[T.Any, T.Any]) -> IO[_datetime.datetime]:  #711 (line in Coconut source)
    """getAccessTime :: MonadIO m => Path b t -> m UTCTime"""  #712 (line in Coconut source)
    return _coconut_tail_call_of(D.getAccessTime)(_plain(path))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTime)  #711 (line in Coconut source)


@_coconut_tco  #716 (line in Coconut source)
def setAccessTime(path: Path[T.Any, T.Any], time: _datetime.datetime) -> IO[Unit]:  #716 (line in Coconut source)
    """setAccessTime :: MonadIO m => Path b t -> UTCTime -> m ()"""  #717 (line in Coconut source)
    return _coconut_tail_call_of(D.setAccessTime)(_plain(path), time)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAccessTime)  #716 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def getModificationTime(path: Path[T.Any, T.Any]) -> IO[_datetime.datetime]:  #721 (line in Coconut source)
    """getModificationTime :: MonadIO m => Path b t -> m UTCTime"""  #722 (line in Coconut source)
    return _coconut_tail_call_of(D.getModificationTime)(_plain(path))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModificationTime)  #721 (line in Coconut source)


@_coconut_tco  #726 (line in Coconut source)
def setModificationTime(path: Path[T.Any, T.Any], time: _datetime.datetime) -> IO[Unit]:  #726 (line in Coconut source)
    """setModificationTime :: MonadIO m => Path b t -> UTCTime -> m ()"""  #727 (line in Coconut source)
    return _coconut_tail_call_of(D.setModificationTime)(_plain(path), time)  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setModificationTime)  #726 (line in Coconut source)


__all__ = [  #731 (line in Coconut source)
    "createDir",  #732 (line in Coconut source)
    "createDirIfMissing",  #733 (line in Coconut source)
    "ensureDir",  #734 (line in Coconut source)
    "removeDir",  #735 (line in Coconut source)
    "removeDirRecur",  #736 (line in Coconut source)
    "removePathForcibly",  #737 (line in Coconut source)
    "renameDir",  #738 (line in Coconut source)
    "renamePath",  #739 (line in Coconut source)
    "listDirRel",  #740 (line in Coconut source)
    "listDir",  #741 (line in Coconut source)
    "WalkAction",  #742 (line in Coconut source)
    "walkDir",  #743 (line in Coconut source)
    "walkDirRel",  #744 (line in Coconut source)
    "walkDirAccum",  #745 (line in Coconut source)
    "walkDirAccumRel",  #746 (line in Coconut source)
    "listDirRecur",  #747 (line in Coconut source)
    "listDirRecurRel",  #748 (line in Coconut source)
    "copyDirRecur",  #749 (line in Coconut source)
    "copyDirRecur_",  #750 (line in Coconut source)
    "getCurrentDir",  #751 (line in Coconut source)
    "setCurrentDir",  #752 (line in Coconut source)
    "withCurrentDir",  #753 (line in Coconut source)
    "getHomeDir",  #754 (line in Coconut source)
    "getUserDocsDir",  #755 (line in Coconut source)
    "getTempDir",  #756 (line in Coconut source)
    "getAppUserDataDir",  #757 (line in Coconut source)
    "getXdgDir",  #758 (line in Coconut source)
    "getXdgDirList",  #759 (line in Coconut source)
    "canonicalizePath",  #760 (line in Coconut source)
    "makeAbsolute",  #761 (line in Coconut source)
    "makeRelative",  #762 (line in Coconut source)
    "makeRelativeToCurrentDir",  #763 (line in Coconut source)
    "resolveFile",  #764 (line in Coconut source)
    "resolveFile_",  #765 (line in Coconut source)
    "resolveDir",  #766 (line in Coconut source)
    "resolveDir_",  #767 (line in Coconut source)
    "removeFile",  #768 (line in Coconut source)
    "renameFile",  #769 (line in Coconut source)
    "copyFile",  #770 (line in Coconut source)
    "getFileSize",  #771 (line in Coconut source)
    "findExecutable",  #772 (line in Coconut source)
    "findFilesWith",  #773 (line in Coconut source)
    "findFiles",  #774 (line in Coconut source)
    "findFile",  #775 (line in Coconut source)
    "createFileLink",  #776 (line in Coconut source)
    "createDirLink",  #777 (line in Coconut source)
    "removeDirLink",  #778 (line in Coconut source)
    "getSymlinkTarget",  #779 (line in Coconut source)
    "isSymlink",  #780 (line in Coconut source)
    "withTempFile",  #781 (line in Coconut source)
    "withTempDir",  #782 (line in Coconut source)
    "withSystemTempFile",  #783 (line in Coconut source)
    "withSystemTempDir",  #784 (line in Coconut source)
    "openTempFile",  #785 (line in Coconut source)
    "openBinaryTempFile",  #786 (line in Coconut source)
    "createTempDir",  #787 (line in Coconut source)
    "doesPathExist",  #788 (line in Coconut source)
    "doesFileExist",  #789 (line in Coconut source)
    "doesDirExist",  #790 (line in Coconut source)
    "isLocationOccupied",  #791 (line in Coconut source)
    "forgivingAbsence",  #792 (line in Coconut source)
    "ignoringAbsence",  #793 (line in Coconut source)
    "getPermissions",  #794 (line in Coconut source)
    "setPermissions",  #795 (line in Coconut source)
    "copyPermissions",  #796 (line in Coconut source)
    "getAccessTime",  #797 (line in Coconut source)
    "setAccessTime",  #798 (line in Coconut source)
    "getModificationTime",  #799 (line in Coconut source)
    "setModificationTime",  #800 (line in Coconut source)
    "WalkFinish",  #801 (line in Coconut source)
    "WalkExclude"]  #802 (line in Coconut source)
