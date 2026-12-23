#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4655e1dd

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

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
from prelude.Path import _coconut_op_U3c_U2f_U3e  #25 (line in Coconut source)
import prelude.System.Directory as D  #26 (line in Coconut source)
import prelude.System.FilePath as F  #27 (line in Coconut source)
import prelude.System.IO as _IO  #28 (line in Coconut source)
from prelude.System.IO import Temp  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _sure(result: T.Any) -> T.Any:  #32 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, result)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sure)  #32 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def _plain(path: Path[T.Any, T.Any]) -> str:  #35 (line in Coconut source)
    return _coconut_tail_call_of(F.dropTrailingPathSeparator)(str(path))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #35 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _is_dir(path: Path[T.Any, T.Any]) -> bool:  #38 (line in Coconut source)
    if not path.path:  #38 (line in Coconut source)
        return True  #38 (line in Coconut source)
    return _coconut_tail_call_of(F.hasTrailingPathSeparator)(path.path)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_dir)  #38 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _absolute_like(path: Path[T.Any, T.Any], found: str) -> T.Any:  #41 (line in Coconut source)
    """An absolute path of the kind that another path is."""  #42 (line in Coconut source)
    return _coconut_tail_call_of(_sure)((_abs_dir if _is_dir(path) else _abs_file)(found))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_absolute_like)  #41 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _relative_like(path: Path[T.Any, T.Any], found: str) -> T.Any:  #46 (line in Coconut source)
    return _coconut_tail_call_of(_sure)((_rel_dir if _is_dir(path) else _rel_file)(found))  #47 (line in Coconut source)


# Directories:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relative_like)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def createDir(path: Path[T.Any, Dir]) -> IO[Unit]:  #53 (line in Coconut source)
    """createDir :: MonadIO m => Path b Dir -> m ()"""  #54 (line in Coconut source)
    return _coconut_tail_call_of(D.createDirectory)(_plain(path))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDir)  #53 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def createDirIfMissing(parents: bool, path: Path[T.Any, Dir]) -> IO[Unit]:  #58 (line in Coconut source)
    """createDirIfMissing :: MonadIO m => Bool -> Path b Dir -> m ()"""  #59 (line in Coconut source)
    return _coconut_tail_call_of(D.createDirectoryIfMissing)(parents, _plain(path))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirIfMissing)  #58 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def ensureDir(path: Path[T.Any, Dir]) -> IO[Unit]:  #63 (line in Coconut source)
    """ensureDir :: MonadIO m => Path b Dir -> m () -- makes it, and those that it's in, if they aren't there"""  #64 (line in Coconut source)
    return _coconut_tail_call_of(createDirIfMissing)(True, path)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensureDir)  #63 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def removeDir(path: Path[T.Any, Dir]) -> IO[Unit]:  #68 (line in Coconut source)
    """removeDir :: MonadIO m => Path b Dir -> m () -- an empty one"""  #69 (line in Coconut source)
    return _coconut_tail_call_of(D.removeDirectory)(_plain(path))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDir)  #68 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def removeDirRecur(path: Path[T.Any, Dir]) -> IO[Unit]:  #73 (line in Coconut source)
    """removeDirRecur :: MonadIO m => Path b Dir -> m () -- with everything in it"""  #74 (line in Coconut source)
    return _coconut_tail_call_of(D.removeDirectoryRecursive)(_plain(path))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDirRecur)  #73 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def removePathForcibly(path: Path[T.Any, T.Any]) -> IO[Unit]:  #78 (line in Coconut source)
    """removePathForcibly :: MonadIO m => Path b t -> m ()"""  #79 (line in Coconut source)
    return _coconut_tail_call_of(D.removePathForcibly)(_plain(path))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removePathForcibly)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def renameDir(old: Path[T.Any, Dir], new: Path[T.Any, Dir]) -> IO[Unit]:  #83 (line in Coconut source)
    """renameDir :: MonadIO m => Path b0 Dir -> Path b1 Dir -> m ()"""  #84 (line in Coconut source)
    return _coconut_tail_call_of(D.renameDirectory)(_plain(old), _plain(new))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renameDir)  #83 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def renamePath(old: Path[T.Any, _coconut_typevar_K_0], new: Path[T.Any, _coconut_typevar_K_0]) -> IO[Unit]:  #88 (line in Coconut source)
    """renamePath :: MonadIO m => Path b0 t -> Path b1 t -> m ()"""  #89 (line in Coconut source)
    return _coconut_tail_call_of(D.renamePath)(_plain(old), _plain(new))  #90 (line in Coconut source)


# What's in them:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renamePath)  #88 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #95 (line in Coconut source)
if TYPE_CHECKING:  #95 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[T.List[Path[_coconut_typevar_B_0, Dir]], T.List[Path[_coconut_typevar_B_0, File]]])', type_params=(_coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[T.List[Path[_coconut_typevar_B_0, Dir]], T.List[Path[_coconut_typevar_B_0, File]]])', _coconut.globals(), None, None, (_coconut_typevar_B_0,))  #95 (line in Coconut source)



def _found_in(directory: str) -> _Found[Rel]:  #98 (line in Coconut source)
    names = sorted(_os.listdir(directory))  #99 (line in Coconut source)
    are_dirs = [_os.path.isdir(_os.path.join(directory, name)) for name in names]  #100 (line in Coconut source)
    return (  #101 (line in Coconut source)
        [_sure(_rel_dir(name)) for name, is_dir in zip(names, are_dirs) if is_dir],  #102 (line in Coconut source)
        [_sure(_rel_file(name)) for name, is_dir in zip(names, are_dirs) if not is_dir])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found_in)  #98 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #107 (line in Coconut source)

def _within(directory: Path[_coconut_typevar_B_1, Dir], found: _Found[Rel]) -> _Found[_coconut_typevar_B_1]:  #107 (line in Coconut source)
    _coconut_where_dirs_0, _coconut_where_files_0 = found  #109 (line in Coconut source)


    return [(_coconut_op_U3c_U2f_U3e)(directory, d) for d in _coconut_where_dirs_0], [(_coconut_op_U3c_U2f_U3e)(directory, f) for f in _coconut_where_files_0]  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #107 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def listDirRel(path: Path[T.Any, Dir]) -> IO[_Found[Rel]]:  #112 (line in Coconut source)
    """listDirRel :: MonadIO m => Path b Dir -> m ([Path Rel Dir], [Path Rel File]) -- in order"""  #113 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _found_in(str(path)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDirRel)  #112 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def listDir(path: Path[T.Any, Dir]) -> IO[_Found[Abs]]:  #117 (line in Coconut source)
    """listDir :: MonadIO m => Path b Dir -> m ([Path Abs Dir], [Path Abs File])"""  #118 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _within(_sure(_abs_dir(_os.path.abspath(path))), _found_in(str(path))))  #119 (line in Coconut source)


# Walks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDir)  #117 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #125 (line in Coconut source)
class _coconut_union_WalkAction(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_B_2]):  #125 (line in Coconut source)
    """data WalkAction b = WalkFinish | WalkExclude [Path b Dir] -- what a walk does after a directory"""  #126 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_WalkAction[_coconut.typing.Any]], ...]]'  #125 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_WalkAction[_coconut.typing.Any]]]'  #125 (line in Coconut source)
    else:  #125 (line in Coconut source)
        _coconut_union_variants = ('WalkFinish', 'WalkExclude')  #125 (line in Coconut source)
_coconut.class_named(_coconut_py_str('WalkAction'))(_coconut_union_WalkAction)  #125 (line in Coconut source)
class WalkFinish(_coconut_union_WalkAction[_coconut_typevar_B_2], _coconut.collections.namedtuple("WalkFinish", ()), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ()  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)

if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_fields_WalkExclude(_coconut.typing.Tuple['T.List[Path[_coconut_typevar_B_2, Dir]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_2]):  #128 (line in Coconut source)
        __match_args__ = ('excluded',)  #128 (line in Coconut source)
        def __new__(cls, excluded: 'T.List[Path[_coconut_typevar_B_2, Dir]]'):  #128 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def excluded(self) -> 'T.List[Path[_coconut_typevar_B_2, Dir]]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_WalkExclude(_coconut.typing.NamedTuple("WalkExclude", [("excluded", 'T.List[Path[_coconut_typevar_B_2, Dir]]')]), _coconut.typing.Generic[_coconut_typevar_B_2]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class WalkExclude(_coconut_union_WalkAction[_coconut_typevar_B_2], _coconut_data_fields_WalkExclude[_coconut_typevar_B_2], _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('excluded',)  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        excluded: T.List[Path[_coconut_typevar_B_2, Dir]]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (excluded,) = _coconut.data_field_getters(1)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('excluded',))  #128 (line in Coconut source)


#: a directory, what's in it, and what a walk does next
if TYPE_CHECKING:  #125 (line in Coconut source)
    WalkAction = _coconut.typing.Union[WalkFinish[_coconut_typevar_B_2], WalkExclude[_coconut_typevar_B_2]]  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    _coconut_union_WalkAction.__union_variants__ = (WalkFinish, WalkExclude)  #125 (line in Coconut source)
    _coconut_union_WalkAction.__union__ = _coconut_union_WalkAction  #125 (line in Coconut source)
    WalkAction = _coconut_union_WalkAction  #125 (line in Coconut source)

if TYPE_CHECKING:  #132 (line in Coconut source)
    _Handler = _coconut.TypeAliasType("_Handler", '_coconut.typing.Callable[[Path[T.Any, Dir], T.List[Path[T.Any, Dir]], T.List[Path[T.Any, File]]], T.Any]')  # type: _coconut.typing.TypeAlias  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    _Handler = _coconut_type_alias('_Handler', '_coconut.typing.Callable[[Path[T.Any, Dir], T.List[Path[T.Any, Dir]], T.List[Path[T.Any, File]]], T.Any]', _coconut.globals())  #132 (line in Coconut source)



def _identity(directory: Path[T.Any, T.Any]) -> (_coconut.typing.Tuple[int, int]):  #135 (line in Coconut source)
    _coconut_where_stat_0 = _os.stat(directory)  #137 (line in Coconut source)


    return _coconut_where_stat_0.st_dev, _coconut_where_stat_0.st_ino  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #135 (line in Coconut source)


@do  #140 (line in Coconut source)
async def _walk(  #141 (line in Coconut source)
    look: _coconut.typing.Callable[[Path[T.Any, Dir]], IO[_Found[T.Any]]],  #142 (line in Coconut source)
    full: _coconut.typing.Callable[[Path[T.Any, Dir]], Path[T.Any, Dir]],  #143 (line in Coconut source)
    inner: _coconut.typing.Callable[[Path[T.Any, Dir], Path[T.Any, Dir]], Path[T.Any, Dir]],  #144 (line in Coconut source)
    visit: _Handler,  #145 (line in Coconut source)
    pending: T.List[(_coconut.typing.Tuple[Path[T.Any, Dir], frozenset[(_coconut.typing.Tuple[int, int])]])],  #146 (line in Coconut source)
    outputs: T.Tuple[T.Any, ...]=(),  #147 (line in Coconut source)
    ) -> T.Any:  #148 (line in Coconut source)
    """What visit gives for each directory (along with a WalkAction), leaving out the ones that they're inside of."""  #149 (line in Coconut source)
    _coconut_case_match_to_0 = pending  #150 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #151 (line in Coconut source)
    if TYPE_CHECKING:  #151 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #151 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #151 (line in Coconut source)
        _coconut_case_match_check_0 = True  #151 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #151 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
        return pure(outputs)  #152 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #153 (line in Coconut source)
            _coconut_match_set_name_directory = _coconut_sentinel  #153 (line in Coconut source)
            _coconut_match_set_name_above = _coconut_sentinel  #153 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #153 (line in Coconut source)
            directory = _coconut_sentinel  #153 (line in Coconut source)
            above = _coconut_sentinel  #153 (line in Coconut source)
            rest = _coconut_sentinel  #153 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #153 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_0)  #153 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_0) >= 1:  #153 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #153 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #153 (line in Coconut source)
                    _coconut_match_set_name_directory = _coconut_match_temp_1[0]  #153 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_1[1]  #153 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0[1:]  #153 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_2  #153 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #153 (line in Coconut source)
        if _coconut_case_match_check_0:  #153 (line in Coconut source)
            directory = _coconut_match_set_name_directory  #153 (line in Coconut source)
            above = _coconut_match_set_name_above  #153 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #153 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #153 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(directory, above), *rest]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #153 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                try: assert pending is not None  #153 (line in Coconut source)
                finally: pass  #153 (line in Coconut source)
            this = await liftIO(IO(lambda: _identity(full(directory))))  #154 (line in Coconut source)
            if this in above:  #155 (line in Coconut source)
                return _walk(look, full, inner, visit, rest, outputs)  #156 (line in Coconut source)
            dirs, files = await liftIO(look(directory))  #157 (line in Coconut source)
            output, action = await visit(directory, dirs, files)  #158 (line in Coconut source)
            _coconut_case_match_to_1 = action  #159 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #160 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, WalkFinish):  #160 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is WalkFinish and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, WalkFinish, 'WalkFinish', 0)  #160 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #160 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #160 (line in Coconut source)
                return pure((*outputs, output))  #161 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #162 (line in Coconut source)
                if TYPE_CHECKING:  #162 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #162 (line in Coconut source)
                    _coconut_match_set_name_excluded = _coconut_sentinel  #162 (line in Coconut source)
                    excluded = _coconut_sentinel  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, WalkExclude):  #162 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is WalkExclude and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, WalkExclude, 'WalkExclude', 1)  #162 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_excluded = _coconut_match_temp_4[0]  #162 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #162 (line in Coconut source)
                if _coconut_case_match_check_1:  #162 (line in Coconut source)
                    excluded = _coconut_match_set_name_excluded  #162 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #162 (line in Coconut source)
                    next_ = [(inner(directory, d), above | {this}) for d in dirs if d not in excluded]  #163 (line in Coconut source)
                    return _walk(look, full, inner, visit, next_ + rest, (*outputs, output))  #164 (line in Coconut source)


            if _coconut_case_match_check_1 is False:  #159 (line in Coconut source)
                if TYPE_CHECKING:  #159 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #159 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, WalkFinish) or _coconut.isinstance(_coconut_case_match_to_1, WalkExclude):  #159 (line in Coconut source)
                        _coconut.match_already_handled()  #159 (line in Coconut source)
                    else:  #159 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #159 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #159 (line in Coconut source)
                    try: assert not _coconut.isinstance(action, (WalkFinish, WalkExclude))  #159 (line in Coconut source)
                    finally: pass  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_walk)  #140 (line in Coconut source)


@do  #167 (line in Coconut source)
async def _walk_abs(visit: _Handler, path: Path[T.Any, Dir]) -> T.Any:  #168 (line in Coconut source)
    top = await liftIO(makeAbsolute(path))  #169 (line in Coconut source)
    return _walk(listDir, ident, lambda _, d: d, visit, [(top, frozenset()),])  #170 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_walk_abs)  #167 (line in Coconut source)


@do  #173 (line in Coconut source)
async def _walk_rel(visit: _Handler, path: Path[T.Any, Dir]) -> T.Any:  #174 (line in Coconut source)
    top = await liftIO(makeAbsolute(path))  #175 (line in Coconut source)
    return _walk(lambda d: listDirRel((_coconut_op_U3c_U2f_U3e)(top, d)), (_coconut_partial(_coconut_op_U3c_U2f_U3e, top)), (_coconut_op_U3c_U2f_U3e), visit, [(reldir("."), frozenset()),])  #176 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_walk_rel)  #173 (line in Coconut source)


def _silent(handler: _Handler) -> _Handler:  #179 (line in Coconut source)
    return lambda *found: (fmap)(lambda action: ((), action), handler(*found))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_silent)  #179 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def walkDir(  #182 (line in Coconut source)
    handler: _coconut.typing.Callable[[Path[Abs, Dir], T.List[Path[Abs, Dir]], T.List[Path[Abs, File]]], T.Any], path: Path[T.Any, Dir]  #183 (line in Coconut source)
    ) -> T.Any:  #184 (line in Coconut source)
    """
    walkDir :: MonadIO m => (Path Abs Dir -> [Path Abs Dir] -> [Path Abs File] -> m (WalkAction Abs)) ->
        Path b Dir -> m ()
    -- a directory before those in it, following links, except to a
    --  directory that one is in
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _walk_abs(_silent(handler), path))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walkDir)  #182 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def walkDirRel(  #194 (line in Coconut source)
    handler: _coconut.typing.Callable[[Path[Rel, Dir], T.List[Path[Rel, Dir]], T.List[Path[Rel, File]]], T.Any], path: Path[T.Any, Dir]  #195 (line in Coconut source)
    ) -> T.Any:  #196 (line in Coconut source)
    """
    walkDirRel :: MonadIO m => (Path Rel Dir -> [Path Rel Dir] -> [Path Rel File] -> m (WalkAction Rel)) ->
        Path b Dir -> m ()
    -- the first path is from where the walk started, and the others are from the first
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _walk_rel(_silent(handler), path))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walkDirRel)  #194 (line in Coconut source)


def _writing(handler: Maybe[_Handler], writer: _Handler) -> _Handler:  #205 (line in Coconut source)
    @do  #206 (line in Coconut source)
    async def visit(*found: T.Any) -> T.Any:  #207 (line in Coconut source)
        output = await writer(*found)  #208 (line in Coconut source)
        _coconut_case_match_to_2 = handler  #209 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #210 (line in Coconut source)
        if TYPE_CHECKING:  #210 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #210 (line in Coconut source)
            _coconut_match_set_name_decide = _coconut_sentinel  #210 (line in Coconut source)
            decide = _coconut_sentinel  #210 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #210 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #210 (line in Coconut source)
                _coconut_match_set_name_decide = _coconut_match_temp_5[0]  #210 (line in Coconut source)
                _coconut_case_match_check_2 = True  #210 (line in Coconut source)
        if _coconut_case_match_check_2:  #210 (line in Coconut source)
            decide = _coconut_match_set_name_decide  #210 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #210 (line in Coconut source)
            return (fmap)(lambda action: (output, action), decide(*found))  #211 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #212 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #212 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #212 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #212 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #212 (line in Coconut source)
                return pure((output, WalkExclude([])))  #213 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #209 (line in Coconut source)
                    _coconut.match_already_handled()  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #209 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #209 (line in Coconut source)
                try: assert not _coconut.isinstance(handler, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #209 (line in Coconut source)
                finally: pass  #209 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visit, None, lambda: {"T": lambda: T})  #206 (line in Coconut source)


    return visit  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_writing)  #205 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def walkDirAccum(handler: Maybe[_Handler], writer: _Handler, path: Path[T.Any, Dir]) -> T.Any:  #218 (line in Coconut source)
    """
    walkDirAccum :: (MonadIO m, Monoid o) =>
        Maybe (Path Abs Dir -> [Path Abs Dir] -> [Path Abs File] -> m (WalkAction Abs)) ->
        (Path Abs Dir -> [Path Abs Dir] -> [Path Abs File] -> m o) -> Path b Dir -> m o
    -- puts together what the writer gives for each directory
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(mconcat, _walk_abs(_writing(handler, writer), path))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walkDirAccum)  #218 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def walkDirAccumRel(handler: Maybe[_Handler], writer: _Handler, path: Path[T.Any, Dir]) -> T.Any:  #228 (line in Coconut source)
    """
    walkDirAccumRel :: (MonadIO m, Monoid o) =>
        Maybe (Path Rel Dir -> [Path Rel Dir] -> [Path Rel File] -> m (WalkAction Rel)) ->
        (Path Rel Dir -> [Path Rel Dir] -> [Path Rel File] -> m o) -> Path b Dir -> m o
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(mconcat, _walk_rel(_writing(handler, writer), path))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walkDirAccumRel)  #228 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #237 (line in Coconut source)

def _joined(found: _coconut.typing.Sequence[_Found[_coconut_typevar_B_3]]) -> _Found[_coconut_typevar_B_3]:  #237 (line in Coconut source)
    return [d for dirs, _ in found for d in dirs], [f for _, files in found for f in files]  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #237 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def _except_links(directory: Path[T.Any, Dir], dirs: T.List[Path[T.Any, Dir]]) -> IO[WalkAction[T.Any]]:  #241 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: WalkExclude([d for d in dirs if _os.path.islink(_plain((_coconut_op_U3c_U2f_U3e)(directory, d)))]))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_except_links)  #241 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def listDirRecur(path: Path[T.Any, Dir]) -> IO[_Found[Abs]]:  #245 (line in Coconut source)
    """
    listDirRecur :: MonadIO m => Path b Dir -> m ([Path Abs Dir], [Path Abs File])
    -- what's in it, and in the directories in it, but not in links to directories
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: ()).__bind__(lambda _: _walk_abs(  #250 (line in Coconut source)
        lambda _, dirs, files: _except_links(Path(""), dirs).__fmap__(lambda action: ((dirs, files), action)), path  #251 (line in Coconut source)
        )).__fmap__)(_joined)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDirRecur)  #245 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def listDirRecurRel(path: Path[T.Any, Dir]) -> IO[_Found[Rel]]:  #255 (line in Coconut source)
    """listDirRecurRel :: MonadIO m => Path b Dir -> m ([Path Rel Dir], [Path Rel File])"""  #256 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: ()).__bind__(lambda _: _walk_rel(  #257 (line in Coconut source)
        lambda at, dirs, files: _except_links((_coconut_op_U3c_U2f_U3e)(path, at), dirs).__fmap__(lambda action: (_within(at, (dirs, files)), action)),  #258 (line in Coconut source)
        path  #259 (line in Coconut source)
        )).__fmap__)(_joined)  #260 (line in Coconut source)


# Copying:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listDirRecurRel)  #255 (line in Coconut source)


def _copy_link(source: str, target: str) -> (_coconut.typing.Tuple[()]):  #266 (line in Coconut source)
    return _os.symlink(_os.readlink(source), target) or ()  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_link)  #266 (line in Coconut source)


@do  #269 (line in Coconut source)
async def _copy_recursively(  #270 (line in Coconut source)
    keep_permissions: bool, source: Path[T.Any, Dir], target: Path[T.Any, Dir]  #271 (line in Coconut source)
    ) -> IO[Unit]:  #272 (line in Coconut source)
    dirs, files = await listDirRecurRel(source)  #273 (line in Coconut source)
    await ensureDir(target)  #274 (line in Coconut source)
    await mapM_(lambda d: _copy_dir((_coconut_op_U3c_U2f_U3e)(source, d), (_coconut_op_U3c_U2f_U3e)(target, d)), dirs)  #275 (line in Coconut source)
    await mapM_(lambda f: _copy_file((_coconut_op_U3c_U2f_U3e)(source, f), (_coconut_op_U3c_U2f_U3e)(target, f)), files)  #276 (line in Coconut source)
    return mapM_(  #277 (line in Coconut source)
        lambda d: _ignoring(copyPermissions((_coconut_op_U3c_U2f_U3e)(source, d), (_coconut_op_U3c_U2f_U3e)(target, d))), [reldir("."), *dirs]  #278 (line in Coconut source)
        ) if keep_permissions else pure(())  #279 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_recursively)  #269 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _ignoring(action: IO[Unit]) -> IO[Unit]:  #282 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), try_(action, OSError))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignoring)  #282 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _copy_dir(source: Path[T.Any, Dir], target: Path[T.Any, Dir]) -> IO[Unit]:  #285 (line in Coconut source)
    return _coconut_tail_call_of(isSymlink(source).__bind__)(  #286 (line in Coconut source)
        lambda is_link: IO(lambda: _copy_link(_plain(source), _plain(target))) if is_link else ensureDir(target))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_dir)  #285 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _copy_file(source: Path[T.Any, File], target: Path[T.Any, File]) -> IO[Unit]:  #291 (line in Coconut source)
    return _coconut_tail_call_of(isSymlink(source).__bind__)(  #292 (line in Coconut source)
        lambda is_link: IO(lambda: _copy_link(str(source), str(target))) if is_link else copyFile(source, target))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_file)  #291 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def copyDirRecur(source: Path[T.Any, Dir], target: Path[T.Any, Dir]) -> IO[Unit]:  #297 (line in Coconut source)
    """
    copyDirRecur :: MonadIO m => Path b0 Dir -> Path b1 Dir -> m ()
    -- copies links as links, and directories' permissions too
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(_copy_recursively)(True, source, target)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyDirRecur)  #297 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def copyDirRecur_(source: Path[T.Any, Dir], target: Path[T.Any, Dir]) -> IO[Unit]:  #305 (line in Coconut source)
    """copyDirRecur' :: MonadIO m => Path b0 Dir -> Path b1 Dir -> m () -- without directories' permissions"""  #306 (line in Coconut source)
    return _coconut_tail_call_of(_copy_recursively)(False, source, target)  #307 (line in Coconut source)


# Places:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyDirRecur_)  #305 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def _abs_dir_of(found: IO[str]) -> IO[Path[Abs, Dir]]:  #313 (line in Coconut source)
    return _coconut_tail_call_of(found.__fmap__)(_coconut_base_compose(_abs_dir, (_sure, 0, False)))  #313 (line in Coconut source)


#: getCurrentDir :: MonadIO m => m (Path Abs Dir)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abs_dir_of)  #313 (line in Coconut source)


getCurrentDir: IO[Path[Abs, Dir]] = _abs_dir_of(D.getCurrentDirectory)  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #317 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def setCurrentDir(path: Path[T.Any, Dir]) -> IO[Unit]:  #320 (line in Coconut source)
    """setCurrentDir :: MonadIO m => Path b Dir -> m ()"""  #321 (line in Coconut source)
    return _coconut_tail_call_of(D.setCurrentDirectory)(_plain(path))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCurrentDir)  #320 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def withCurrentDir(path: Path[T.Any, Dir], action: T.Any) -> T.Any:  #325 (line in Coconut source)
    """withCurrentDir :: (MonadIO m, MonadMask m) => Path b Dir -> m a -> m a"""  #326 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #327 (line in Coconut source)
        liftIO(getCurrentDir), lambda before: liftIO(setCurrentDir(before)), lambda _: (seqM)(liftIO(setCurrentDir(path)), action))  #328 (line in Coconut source)


#: getHomeDir :: MonadIO m => m (Path Abs Dir)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCurrentDir)  #325 (line in Coconut source)


getHomeDir: IO[Path[Abs, Dir]] = _abs_dir_of(D.getHomeDirectory)  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)

#: getUserDocsDir :: MonadIO m => m (Path Abs Dir)
getUserDocsDir: IO[Path[Abs, Dir]] = _abs_dir_of(D.getUserDocumentsDirectory)  #336 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #336 (line in Coconut source)

#: getTempDir :: MonadIO m => m (Path Abs Dir)
getTempDir: IO[Path[Abs, Dir]] = _abs_dir_of((bind)(D.getTemporaryDirectory, D.canonicalizePath))  #339 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #339 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def getAppUserDataDir(app: str) -> IO[Path[Abs, Dir]]:  #342 (line in Coconut source)
    """getAppUserDataDir :: MonadIO m => String -> m (Path Abs Dir)"""  #343 (line in Coconut source)
    return _coconut_tail_call_of(_abs_dir_of)(D.getAppUserDataDirectory(app))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAppUserDataDir)  #342 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def getXdgDir(kind: D.XdgDirectory, suffix: Maybe[Path[Rel, Dir]]=nothing) -> IO[Path[Abs, Dir]]:  #347 (line in Coconut source)
    """getXdgDir :: MonadIO m => XdgDirectory -> Maybe (Path Rel Dir) -> m (Path Abs Dir)"""  #348 (line in Coconut source)
    return _coconut_tail_call_of(_abs_dir_of)(D.getXdgDirectory(kind, maybe("", str, suffix)))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getXdgDir)  #347 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def getXdgDirList(kind: D.XdgDirectoryList) -> IO[T.List[Path[Abs, Dir]]]:  #352 (line in Coconut source)
    """getXdgDirList :: MonadIO m => XdgDirectoryList -> m [Path Abs Dir]"""  #353 (line in Coconut source)
    return _coconut_tail_call_of(D.getXdgDirectoryList(kind).__fmap__)(lambda found: [_sure(_abs_dir(path)) for path in found])  #354 (line in Coconut source)


# Any path:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getXdgDirList)  #352 (line in Coconut source)


def _some(path: _coconut.typing.Union[Path[T.Any, T.Any], SomeBase[T.Any]]) -> Path[T.Any, T.Any]:  #360 (line in Coconut source)
    return path if (isinstance)(path, Path) else path.path  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #360 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def canonicalizePath(path: _coconut.typing.Union[Path[T.Any, _coconut_typevar_K_1], SomeBase[_coconut_typevar_K_1]]) -> IO[Path[Abs, _coconut_typevar_K_1]]:  #364 (line in Coconut source)
    """canonicalizePath :: (AnyPath path, MonadIO m) => path -> m (AbsPath path) -- following links"""  #365 (line in Coconut source)
    return _coconut_tail_call_of(D.canonicalizePath(str(path)).__fmap__)(_coconut_partial(_absolute_like, _some(path)))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizePath)  #364 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #369 (line in Coconut source)
def makeAbsolute(path: _coconut.typing.Union[Path[T.Any, _coconut_typevar_K_2], SomeBase[_coconut_typevar_K_2]]) -> IO[Path[Abs, _coconut_typevar_K_2]]:  #369 (line in Coconut source)
    """makeAbsolute :: (AnyPath path, MonadIO m) => path -> m (AbsPath path)"""  #370 (line in Coconut source)
    return _coconut_tail_call_of(D.makeAbsolute(str(path)).__fmap__)(_coconut_partial(_absolute_like, _some(path)))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAbsolute)  #369 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def makeRelative(directory: Path[Abs, Dir], path: _coconut.typing.Union[Path[T.Any, T.Any], SomeBase[T.Any]]) -> T.Any:  #374 (line in Coconut source)
    """makeRelative :: (AnyPath path, MonadThrow m) => Path Abs Dir -> path -> m (RelPath path)"""  #375 (line in Coconut source)
    _coconut_where_relative_0 = F.makeRelative(str(directory), str(path))  #377 (line in Coconut source)


    if _is_dir(_some(path)):  #376 (line in Coconut source)
        return _coconut_tail_call_of(either)(throwM, pure, _rel_dir(_coconut_where_relative_0))  #376 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, _rel_file(_coconut_where_relative_0))  #376 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelative)  #374 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #380 (line in Coconut source)

@_coconut_tco  #380 (line in Coconut source)
def makeRelativeToCurrentDir(path: _coconut.typing.Union[Path[T.Any, _coconut_typevar_K_3], SomeBase[_coconut_typevar_K_3]]) -> IO[Path[Rel, _coconut_typevar_K_3]]:  #380 (line in Coconut source)
    """makeRelativeToCurrentDir :: (AnyPath path, MonadIO m) => path -> m (RelPath path)"""  #381 (line in Coconut source)
    return _coconut_tail_call_of(getCurrentDir.__bind__)(lambda here: makeRelative(here, path))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelativeToCurrentDir)  #380 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def _resolved(directory: Path[Abs, Dir], path: str) -> IO[str]:  #385 (line in Coconut source)
    return _coconut_tail_call_of(D.canonicalizePath)(F.combine(str(directory), path))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #385 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def resolveFile(directory: Path[Abs, Dir], path: str) -> IO[Path[Abs, File]]:  #388 (line in Coconut source)
    """resolveFile :: MonadIO m => Path Abs Dir -> FilePath -> m (Path Abs File) -- any path, even with .. in it"""  #389 (line in Coconut source)
    return _coconut_tail_call_of(_resolved(directory, path).__fmap__)(_coconut_base_compose(_abs_file, (_sure, 0, False)))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveFile)  #388 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def resolveFile_(path: str) -> IO[Path[Abs, File]]:  #393 (line in Coconut source)
    """resolveFile' :: MonadIO m => FilePath -> m (Path Abs File) -- from the current directory"""  #394 (line in Coconut source)
    return _coconut_tail_call_of(getCurrentDir.__bind__)(_coconut_complex_partial(resolveFile, {1: path}, 2, ()))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveFile_)  #393 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def resolveDir(directory: Path[Abs, Dir], path: str) -> IO[Path[Abs, Dir]]:  #398 (line in Coconut source)
    """resolveDir :: MonadIO m => Path Abs Dir -> FilePath -> m (Path Abs Dir)"""  #399 (line in Coconut source)
    return _coconut_tail_call_of(_abs_dir_of)(_resolved(directory, path))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveDir)  #398 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def resolveDir_(path: str) -> IO[Path[Abs, Dir]]:  #403 (line in Coconut source)
    """resolveDir' :: MonadIO m => FilePath -> m (Path Abs Dir)"""  #404 (line in Coconut source)
    return _coconut_tail_call_of(getCurrentDir.__bind__)(_coconut_complex_partial(resolveDir, {1: path}, 2, ()))  #405 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveDir_)  #403 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def removeFile(path: Path[T.Any, File]) -> IO[Unit]:  #411 (line in Coconut source)
    """removeFile :: MonadIO m => Path b File -> m ()"""  #412 (line in Coconut source)
    return _coconut_tail_call_of(D.removeFile)(str(path))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeFile)  #411 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def renameFile(old: Path[T.Any, File], new: Path[T.Any, File]) -> IO[Unit]:  #416 (line in Coconut source)
    """renameFile :: MonadIO m => Path b0 File -> Path b1 File -> m ()"""  #417 (line in Coconut source)
    return _coconut_tail_call_of(D.renameFile)(str(old), str(new))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renameFile)  #416 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def copyFile(source: Path[T.Any, File], target: Path[T.Any, File]) -> IO[Unit]:  #421 (line in Coconut source)
    """copyFile :: MonadIO m => Path b0 File -> Path b1 File -> m ()"""  #422 (line in Coconut source)
    return _coconut_tail_call_of(D.copyFile)(str(source), str(target))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyFile)  #421 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def getFileSize(path: Path[T.Any, File]) -> IO[int]:  #426 (line in Coconut source)
    """getFileSize :: MonadIO m => Path b File -> m Integer"""  #427 (line in Coconut source)
    return _coconut_tail_call_of(D.getFileSize)(str(path))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFileSize)  #426 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def findExecutable(name: Path[Rel, File]) -> IO[Maybe[Path[Abs, File]]]:  #431 (line in Coconut source)
    """findExecutable :: MonadIO m => Path Rel File -> m (Maybe (Path Abs File))"""  #432 (line in Coconut source)
    return _coconut_tail_call_of(D.findExecutable(str(name)).__fmap__)(lambda found: found.__fmap__(_coconut_base_compose(_abs_file, (_sure, 0, False))))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findExecutable)  #431 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def findFilesWith(  #436 (line in Coconut source)
    p: _coconut.typing.Callable[[Path[Abs, File]], IO[bool]], directories: _coconut.typing.Iterable[Path[T.Any, Dir]], file: Path[Rel, File]  #437 (line in Coconut source)
    ) -> IO[T.List[Path[Abs, File]]]:  #438 (line in Coconut source)
    """
    findFilesWith :: MonadIO m => (Path Abs File -> m Bool) -> [Path b Dir] -> Path Rel File -> m [Path Abs File]
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(mapM(makeAbsolute, list(directories)).__bind__)(lambda found: filterM(  #442 (line in Coconut source)
        lambda path: doesFileExist(path).__bind__(lambda exists: p(path) if exists else pure(False)), [(_coconut_op_U3c_U2f_U3e)(d, file) for d in found]))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFilesWith)  #436 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def findFiles(directories: _coconut.typing.Iterable[Path[T.Any, Dir]], file: Path[Rel, File]) -> IO[T.List[Path[Abs, File]]]:  #447 (line in Coconut source)
    """findFiles :: MonadIO m => [Path b Dir] -> Path Rel File -> m [Path Abs File]"""  #448 (line in Coconut source)
    return _coconut_tail_call_of(findFilesWith)(lambda _: pure(True), directories, file)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFiles)  #447 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def findFile(directories: _coconut.typing.Iterable[Path[T.Any, Dir]], file: Path[Rel, File]) -> IO[Maybe[Path[Abs, File]]]:  #452 (line in Coconut source)
    """findFile :: MonadIO m => [Path b Dir] -> Path Rel File -> m (Maybe (Path Abs File)) -- in the first that has it"""  #453 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #454 (line in Coconut source)
        lambda: (listToMaybe)(  #458 (line in Coconut source)
        _coconut_iter_getitem(((filter)(lambda path: unIO(doesFileExist(path)),  #456 (line in Coconut source)
        (map)(lambda directory: (_coconut_op_U3c_U2f_U3e)(unIO(makeAbsolute(directory)), file),  #455 (line in Coconut source)
        directories))), (_coconut.slice(None, 1)))))  #454 (line in Coconut source)


# Links:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findFile)  #452 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def createFileLink(target: Path[T.Any, File], link: Path[T.Any, File]) -> IO[Unit]:  #465 (line in Coconut source)
    """createFileLink :: MonadIO m => Path b0 File -> Path b1 File -> m ()"""  #466 (line in Coconut source)
    return _coconut_tail_call_of(D.createFileLink)(str(target), str(link))  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createFileLink)  #465 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def createDirLink(target: Path[T.Any, Dir], link: Path[T.Any, Dir]) -> IO[Unit]:  #470 (line in Coconut source)
    """createDirLink :: MonadIO m => Path b0 Dir -> Path b1 Dir -> m ()"""  #471 (line in Coconut source)
    return _coconut_tail_call_of(D.createDirectoryLink)(str(target), _plain(link))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirLink)  #470 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def removeDirLink(link: Path[T.Any, Dir]) -> IO[Unit]:  #475 (line in Coconut source)
    """removeDirLink :: MonadIO m => Path b Dir -> m ()"""  #476 (line in Coconut source)
    return _coconut_tail_call_of(D.removeDirectoryLink)(_plain(link))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeDirLink)  #475 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def getSymlinkTarget(link: Path[T.Any, T.Any]) -> IO[str]:  #480 (line in Coconut source)
    """getSymlinkTarget :: MonadIO m => Path b t -> m FilePath -- which may be from the directory that the link is in"""  #481 (line in Coconut source)
    return _coconut_tail_call_of(D.getSymbolicLinkTarget)(_plain(link))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSymlinkTarget)  #480 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def isSymlink(path: Path[T.Any, T.Any]) -> IO[bool]:  #485 (line in Coconut source)
    """isSymlink :: MonadIO m => Path b t -> m Bool"""  #486 (line in Coconut source)
    return _coconut_tail_call_of(D.pathIsSymbolicLink)(_plain(path))  #487 (line in Coconut source)


# Temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSymlink)  #485 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def withTempFile(directory: Path[T.Any, Dir], template: str, use: _coconut.typing.Callable[[Path[Abs, File], _IO.Handle], T.Any]) -> T.Any:  #493 (line in Coconut source)
    """
    withTempFile :: (MonadIO m, MonadMask m) => Path b Dir -> String -> (Path Abs File -> Handle -> m a) -> m a
    -- a file that's gone after it's used
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(makeAbsolute(directory)), (lambda here: Temp.withTempFile(  #498 (line in Coconut source)
        str(here), template, lambda path, handle: use(_sure(_abs_file(path)), handle))))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempFile)  #493 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def withTempDir(directory: Path[T.Any, Dir], template: str, use: _coconut.typing.Callable[[Path[Abs, Dir]], T.Any]) -> T.Any:  #503 (line in Coconut source)
    """withTempDir :: (MonadIO m, MonadMask m) => Path b Dir -> String -> (Path Abs Dir -> m a) -> m a"""  #504 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(makeAbsolute(directory)), (lambda here: Temp.withTempDirectory(  #505 (line in Coconut source)
        str(here), template, _coconut_base_compose(_abs_dir, (_sure, 0, False), (use, 0, False)))))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempDir)  #503 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def withSystemTempFile(template: str, use: _coconut.typing.Callable[[Path[Abs, File], _IO.Handle], T.Any]) -> T.Any:  #510 (line in Coconut source)
    """withSystemTempFile :: (MonadIO m, MonadMask m) => String -> (Path Abs File -> Handle -> m a) -> m a"""  #511 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(getTempDir), (lambda directory: withTempFile(directory, template, use)))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemTempFile)  #510 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def withSystemTempDir(template: str, use: _coconut.typing.Callable[[Path[Abs, Dir]], T.Any]) -> T.Any:  #515 (line in Coconut source)
    """withSystemTempDir :: (MonadIO m, MonadMask m) => String -> (Path Abs Dir -> m a) -> m a"""  #516 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(getTempDir), (lambda directory: withTempDir(directory, template, use)))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSystemTempDir)  #515 (line in Coconut source)


def _opened(found: (_coconut.typing.Tuple[str, _IO.Handle])) -> (_coconut.typing.Tuple[Path[Abs, File], _IO.Handle]):  #520 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_handle_0 = found  #522 (line in Coconut source)


    return _sure(_abs_file(_coconut_where_path_0)), _coconut_where_handle_0  #521 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #520 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def openTempFile(directory: Path[T.Any, Dir], template: str) -> IO[(_coconut.typing.Tuple[Path[Abs, File], _IO.Handle])]:  #525 (line in Coconut source)
    """openTempFile :: MonadIO m => Path b Dir -> String -> m (Path Abs File, Handle) -- which nothing removes"""  #526 (line in Coconut source)
    return _coconut_tail_call_of(makeAbsolute(directory).__bind__(lambda here: _IO.openTempFile(str(here), template)).__fmap__)(_opened)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openTempFile)  #525 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def openBinaryTempFile(directory: Path[T.Any, Dir], template: str) -> IO[(_coconut.typing.Tuple[Path[Abs, File], _IO.Handle])]:  #530 (line in Coconut source)
    """openBinaryTempFile :: MonadIO m => Path b Dir -> String -> m (Path Abs File, Handle)"""  #531 (line in Coconut source)
    return _coconut_tail_call_of(makeAbsolute(directory).__bind__(lambda here: _IO.openBinaryTempFile(str(here), template)).__fmap__)(_opened)  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openBinaryTempFile)  #530 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def createTempDir(directory: Path[T.Any, Dir], template: str) -> IO[Path[Abs, Dir]]:  #535 (line in Coconut source)
    """createTempDir :: MonadIO m => Path b Dir -> String -> m (Path Abs Dir)"""  #536 (line in Coconut source)
    return _coconut_tail_call_of(makeAbsolute(directory).__bind__)(lambda here: _abs_dir_of(Temp.createTempDirectory(str(here), template)))  #537 (line in Coconut source)


# Questions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTempDir)  #535 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def doesPathExist(path: Path[T.Any, T.Any]) -> IO[bool]:  #543 (line in Coconut source)
    """doesPathExist :: MonadIO m => Path b t -> m Bool"""  #544 (line in Coconut source)
    return _coconut_tail_call_of(D.doesPathExist)(_plain(path))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesPathExist)  #543 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def doesFileExist(path: Path[T.Any, File]) -> IO[bool]:  #548 (line in Coconut source)
    """doesFileExist :: MonadIO m => Path b File -> m Bool"""  #549 (line in Coconut source)
    return _coconut_tail_call_of(D.doesFileExist)(str(path))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesFileExist)  #548 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def doesDirExist(path: Path[T.Any, Dir]) -> IO[bool]:  #553 (line in Coconut source)
    """doesDirExist :: MonadIO m => Path b Dir -> m Bool"""  #554 (line in Coconut source)
    return _coconut_tail_call_of(D.doesDirectoryExist)(_plain(path))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doesDirExist)  #553 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def isLocationOccupied(path: Path[T.Any, T.Any]) -> IO[bool]:  #558 (line in Coconut source)
    """isLocationOccupied :: MonadIO m => Path b t -> m Bool -- by a file or a directory, whichever the path is of"""  #559 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.path.exists(_plain(path)))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLocationOccupied)  #558 (line in Coconut source)


@_coconut_tco  #563 (line in Coconut source)
def forgivingAbsence(action: T.Any) -> T.Any:  #563 (line in Coconut source)
    """forgivingAbsence :: (MonadIO m, MonadCatch m) => m a -> m (Maybe a) -- Nothing if something doesn't exist"""  #564 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(  #565 (line in Coconut source)
        lambda err: Just(()) if (isinstance)(err, FileNotFoundError) else nothing, (fmap)(Just, action), lambda _: pure(nothing))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forgivingAbsence)  #563 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def ignoringAbsence(action: T.Any) -> T.Any:  #570 (line in Coconut source)
    """ignoringAbsence :: (MonadIO m, MonadCatch m) => m a -> m ()"""  #571 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), forgivingAbsence(action))  #572 (line in Coconut source)


# Permissions and times:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoringAbsence)  #570 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def getPermissions(path: Path[T.Any, T.Any]) -> IO[D.Permissions]:  #578 (line in Coconut source)
    """getPermissions :: MonadIO m => Path b t -> m Permissions"""  #579 (line in Coconut source)
    return _coconut_tail_call_of(D.getPermissions)(_plain(path))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPermissions)  #578 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def setPermissions(path: Path[T.Any, T.Any], permissions: D.Permissions) -> IO[Unit]:  #583 (line in Coconut source)
    """setPermissions :: MonadIO m => Path b t -> Permissions -> m ()"""  #584 (line in Coconut source)
    return _coconut_tail_call_of(D.setPermissions)(_plain(path), permissions)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPermissions)  #583 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def copyPermissions(source: Path[T.Any, T.Any], target: Path[T.Any, T.Any]) -> IO[Unit]:  #588 (line in Coconut source)
    """copyPermissions :: MonadIO m => Path b0 t0 -> Path b1 t1 -> m ()"""  #589 (line in Coconut source)
    return _coconut_tail_call_of(D.copyPermissions)(_plain(source), _plain(target))  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyPermissions)  #588 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def getAccessTime(path: Path[T.Any, T.Any]) -> IO[_datetime.datetime]:  #593 (line in Coconut source)
    """getAccessTime :: MonadIO m => Path b t -> m UTCTime"""  #594 (line in Coconut source)
    return _coconut_tail_call_of(D.getAccessTime)(_plain(path))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAccessTime)  #593 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def setAccessTime(path: Path[T.Any, T.Any], time: _datetime.datetime) -> IO[Unit]:  #598 (line in Coconut source)
    """setAccessTime :: MonadIO m => Path b t -> UTCTime -> m ()"""  #599 (line in Coconut source)
    return _coconut_tail_call_of(D.setAccessTime)(_plain(path), time)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAccessTime)  #598 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def getModificationTime(path: Path[T.Any, T.Any]) -> IO[_datetime.datetime]:  #603 (line in Coconut source)
    """getModificationTime :: MonadIO m => Path b t -> m UTCTime"""  #604 (line in Coconut source)
    return _coconut_tail_call_of(D.getModificationTime)(_plain(path))  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getModificationTime)  #603 (line in Coconut source)


@_coconut_tco  #608 (line in Coconut source)
def setModificationTime(path: Path[T.Any, T.Any], time: _datetime.datetime) -> IO[Unit]:  #608 (line in Coconut source)
    """setModificationTime :: MonadIO m => Path b t -> UTCTime -> m ()"""  #609 (line in Coconut source)
    return _coconut_tail_call_of(D.setModificationTime)(_plain(path), time)  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setModificationTime)  #608 (line in Coconut source)


__all__ = [  #613 (line in Coconut source)
    "createDir",  #614 (line in Coconut source)
    "createDirIfMissing",  #615 (line in Coconut source)
    "ensureDir",  #616 (line in Coconut source)
    "removeDir",  #617 (line in Coconut source)
    "removeDirRecur",  #618 (line in Coconut source)
    "removePathForcibly",  #619 (line in Coconut source)
    "renameDir",  #620 (line in Coconut source)
    "renamePath",  #621 (line in Coconut source)
    "listDirRel",  #622 (line in Coconut source)
    "listDir",  #623 (line in Coconut source)
    "WalkAction",  #624 (line in Coconut source)
    "walkDir",  #625 (line in Coconut source)
    "walkDirRel",  #626 (line in Coconut source)
    "walkDirAccum",  #627 (line in Coconut source)
    "walkDirAccumRel",  #628 (line in Coconut source)
    "listDirRecur",  #629 (line in Coconut source)
    "listDirRecurRel",  #630 (line in Coconut source)
    "copyDirRecur",  #631 (line in Coconut source)
    "copyDirRecur_",  #632 (line in Coconut source)
    "getCurrentDir",  #633 (line in Coconut source)
    "setCurrentDir",  #634 (line in Coconut source)
    "withCurrentDir",  #635 (line in Coconut source)
    "getHomeDir",  #636 (line in Coconut source)
    "getUserDocsDir",  #637 (line in Coconut source)
    "getTempDir",  #638 (line in Coconut source)
    "getAppUserDataDir",  #639 (line in Coconut source)
    "getXdgDir",  #640 (line in Coconut source)
    "getXdgDirList",  #641 (line in Coconut source)
    "canonicalizePath",  #642 (line in Coconut source)
    "makeAbsolute",  #643 (line in Coconut source)
    "makeRelative",  #644 (line in Coconut source)
    "makeRelativeToCurrentDir",  #645 (line in Coconut source)
    "resolveFile",  #646 (line in Coconut source)
    "resolveFile_",  #647 (line in Coconut source)
    "resolveDir",  #648 (line in Coconut source)
    "resolveDir_",  #649 (line in Coconut source)
    "removeFile",  #650 (line in Coconut source)
    "renameFile",  #651 (line in Coconut source)
    "copyFile",  #652 (line in Coconut source)
    "getFileSize",  #653 (line in Coconut source)
    "findExecutable",  #654 (line in Coconut source)
    "findFilesWith",  #655 (line in Coconut source)
    "findFiles",  #656 (line in Coconut source)
    "findFile",  #657 (line in Coconut source)
    "createFileLink",  #658 (line in Coconut source)
    "createDirLink",  #659 (line in Coconut source)
    "removeDirLink",  #660 (line in Coconut source)
    "getSymlinkTarget",  #661 (line in Coconut source)
    "isSymlink",  #662 (line in Coconut source)
    "withTempFile",  #663 (line in Coconut source)
    "withTempDir",  #664 (line in Coconut source)
    "withSystemTempFile",  #665 (line in Coconut source)
    "withSystemTempDir",  #666 (line in Coconut source)
    "openTempFile",  #667 (line in Coconut source)
    "openBinaryTempFile",  #668 (line in Coconut source)
    "createTempDir",  #669 (line in Coconut source)
    "doesPathExist",  #670 (line in Coconut source)
    "doesFileExist",  #671 (line in Coconut source)
    "doesDirExist",  #672 (line in Coconut source)
    "isLocationOccupied",  #673 (line in Coconut source)
    "forgivingAbsence",  #674 (line in Coconut source)
    "ignoringAbsence",  #675 (line in Coconut source)
    "getPermissions",  #676 (line in Coconut source)
    "setPermissions",  #677 (line in Coconut source)
    "copyPermissions",  #678 (line in Coconut source)
    "getAccessTime",  #679 (line in Coconut source)
    "setAccessTime",  #680 (line in Coconut source)
    "getModificationTime",  #681 (line in Coconut source)
    "setModificationTime",  #682 (line in Coconut source)
    "WalkFinish",  #683 (line in Coconut source)
    "WalkExclude"]  #684 (line in Coconut source)
