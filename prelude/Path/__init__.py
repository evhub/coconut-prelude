#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfde531fe

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Path/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Path (the path package): file paths that know if they're absolute, and if
they're of files or directories, so that a type checker can tell when one is
used in the wrong place.

    home = absdir("/home/ann")           # Path[Abs, Dir]
    notes = home </> relfile("notes.md") # Path[Abs, File]
    relfile("a.md") </> notes            # isn't well typed

A Path is a normalized one: there are no "..", and a directory's ends with a
slash. It can be used anywhere in Python that takes a path, such as open.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.show import show  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import either  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Control.Exception import throw  #19 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #20 (line in Coconut source)
import prelude.System.FilePath as F  #21 (line in Coconut source)


class Abs():  #24 (line in Coconut source)
    """data Abs -- an absolute path"""  #25 (line in Coconut source)


class Rel():  #28 (line in Coconut source)
    """data Rel -- a relative path"""  #29 (line in Coconut source)


class File():  #32 (line in Coconut source)
    """data File -- a file's path"""  #33 (line in Coconut source)


class Dir():  #36 (line in Coconut source)
    """data Dir -- a directory's path"""  #37 (line in Coconut source)


class PathException(Exception):  #40 (line in Coconut source)
    """
    data PathException = InvalidAbsDir FilePath | InvalidRelDir FilePath | InvalidAbsFile FilePath
        | InvalidRelFile FilePath | InvalidFile FilePath | InvalidDir FilePath | NotAProperPrefix FilePath FilePath
        | HasNoExtension FilePath | InvalidExtension String
    """  #45 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #47 (line in Coconut source)
        return type(self) is type(other) and self.args == other.args  #47 (line in Coconut source)


    def __hash__(self) -> int:  #49 (line in Coconut source)
        return hash((type(self), self.args))  #49 (line in Coconut source)


    def __str__(self) -> str:  #51 (line in Coconut source)
        return " ".join([type(self).__name__, *map(show, self.args)])  #51 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #51 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #51 (line in Coconut source)

class InvalidAbsDir(PathException): pass  #54 (line in Coconut source)
class InvalidRelDir(PathException): pass  #55 (line in Coconut source)
class InvalidAbsFile(PathException): pass  #56 (line in Coconut source)
class InvalidRelFile(PathException): pass  #57 (line in Coconut source)
class InvalidFile(PathException): pass  #58 (line in Coconut source)
class InvalidDir(PathException): pass  #59 (line in Coconut source)
class NotAProperPrefix(PathException): pass  #60 (line in Coconut source)
class HasNoExtension(PathException): pass  #61 (line in Coconut source)


class InvalidExtension(PathException):  #64 (line in Coconut source)
    def __str__(self) -> str:  #65 (line in Coconut source)
        return (f"Invalid extension [{self.args[0]}]. A valid extension starts with a '.' followed by one or more "  #66 (line in Coconut source)
            + "characters other than '.', and it must be a valid filename, notably it cannot include a path separator.")  #67 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #65 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #65 (line in Coconut source)

_REL_ROOT = "." + F.pathSeparator  #71 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #73 (line in Coconut source)
if TYPE_CHECKING:  #73 (line in Coconut source)
    _Result = _coconut.TypeAliasType("_Result", 'Either[PathException, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _Result = _coconut_type_alias('_Result', 'Either[PathException, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #73 (line in Coconut source)



_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_T__0 = _coconut.typing.TypeVar("_coconut_typevar_T__0", infer_variance=True)  #77 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    class _coconut_data_fields_Path(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_T__0]):  #77 (line in Coconut source)
        __match_args__ = ('path',)  #77 (line in Coconut source)
        def __new__(cls, path: 'str') -> 'Path[_coconut.typing.Any, _coconut.typing.Any]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def path(self) -> 'str':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    class _coconut_data_fields_Path(_coconut.typing.NamedTuple("Path", [("path", 'str')]), _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_T__0]):  #77 (line in Coconut source)
        __slots__ = ()  #77 (line in Coconut source)
@derive_data_methods  #76 (line in Coconut source)
class Path(_coconut_data_fields_Path[_coconut_typevar_B_0, _coconut_typevar_T__0], _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_T__0]):  #77 (line in Coconut source)
    """
    newtype Path b t = Path FilePath -- b is Abs or Rel, and t is File or Dir
    instance ToJSON (Path b t); instance FromJSON (Path b t); …
    """  #81 (line in Coconut source)

    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('path',)  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        path: str  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

    def __fspath__(self) -> str:  #83 (line in Coconut source)
        return self.path or _REL_ROOT  #83 (line in Coconut source)


    def __str__(self) -> str:  #85 (line in Coconut source)
        return self.path or _REL_ROOT  #85 (line in Coconut source)


    def __repr__(self) -> str:  #87 (line in Coconut source)
        return f"<Path {str(self)!r}>"  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __show__(self) -> str:  #89 (line in Coconut source)
        return _coconut_tail_call_of(show)(str(self))  #89 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #91 (line in Coconut source)
        return self.path < other.path if (isinstance)(other, Path) else NotImplemented  #91 (line in Coconut source)


    def __toJSONKey__(self) -> str:  #93 (line in Coconut source)
        return str(self)  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #95 (line in Coconut source)
        from prelude.Data.Aeson import String  #96 (line in Coconut source)

        return _coconut_tail_call_of(String)(str(self))  #98 (line in Coconut source)


    @staticmethod  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def __parseJSON__(value: T.Any, base: T.Any=T.Any, kind: T.Any=T.Any) -> T.Any:  #101 (line in Coconut source)
        """A Path[Abs, File], and so on."""  #102 (line in Coconut source)
        from prelude.Data.Aeson import withText  #103 (line in Coconut source)

        return _coconut_tail_call_of(withText)("Path", _coconut_partial(_fromJSON, base, kind), value)  #105 (line in Coconut source)


    @staticmethod  #107 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def __fromJSONKey__(key: str, base: T.Any=T.Any, kind: T.Any=T.Any) -> T.Any:  #108 (line in Coconut source)
        return _coconut_tail_call_of(_fromJSON)(base, kind, key)  #108 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #108 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def _fromJSON(base: T.Any, kind: T.Any, text: str) -> T.Any:  #111 (line in Coconut source)
    parsers = {  #112 (line in Coconut source)
        (Abs, Dir): _abs_dir, (Rel, Dir): _rel_dir, (Abs, File): _abs_file, (Rel, File): _rel_file}  #113 (line in Coconut source)
    if (base, kind) not in parsers:  #115 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Path: the type has to say what kind of path it is, such as Path[Abs, File]")  #116 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda err: Left(str(err)), Right, parsers[base, kind](text))  #117 (line in Coconut source)


# Making them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fromJSON)  #111 (line in Coconut source)


def _has_parent(path: str) -> bool:  #123 (line in Coconut source)
    return ".." in path.split(F.pathSeparator)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_parent)  #123 (line in Coconut source)


def _single_lead(path: str) -> str:  #126 (line in Coconut source)
    return F.pathSeparator + path.lstrip(F.pathSeparator) if path.startswith(F.pathSeparator) else path  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single_lead)  #126 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _file(path: str) -> str:  #130 (line in Coconut source)
    return _coconut_tail_call_of(_single_lead)(F.normalise(path))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file)  #130 (line in Coconut source)


def _directory(path: str) -> str:  #133 (line in Coconut source)
    _coconut_where_ended_0 = F.addTrailingPathSeparator(_file(path))  #135 (line in Coconut source)


    return "" if _coconut_where_ended_0 == _REL_ROOT else _coconut_where_ended_0  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directory)  #133 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _abs_dir(path: str) -> _Result[Path[Abs, Dir]]:  #138 (line in Coconut source)
    if (F.isAbsolute(path) and not _has_parent(path) and F.isValid(path)):  #140 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_directory(path)))  #139 (line in Coconut source)
    return _coconut_tail_call_of(Left)(InvalidAbsDir(path))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abs_dir)  #138 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _rel_dir(path: str) -> _Result[Path[Rel, Dir]]:  #144 (line in Coconut source)
    if (path and not F.isAbsolute(path) and not _has_parent(path) and F.isValid(path)):  #146 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_directory(path)))  #145 (line in Coconut source)
    return _coconut_tail_call_of(Left)(InvalidRelDir(path))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rel_dir)  #144 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _is_file(path: str) -> bool:  #150 (line in Coconut source)
    if not (path not in ("", ".")):  #151 (line in Coconut source)
        return False  #151 (line in Coconut source)
    if F.hasTrailingPathSeparator(path):  #152 (line in Coconut source)
        return False  #152 (line in Coconut source)
    if _has_parent(path):  #153 (line in Coconut source)
        return False  #153 (line in Coconut source)
    return _coconut_tail_call_of(F.isValid)(path)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_file)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _abs_file(path: str) -> _Result[Path[Abs, File]]:  #158 (line in Coconut source)
    if F.isAbsolute(path) and _is_file(path) and _is_file(_file(path)):  #159 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_file(path)))  #159 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #159 (line in Coconut source)
        InvalidAbsFile(path))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abs_file)  #158 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _rel_file(path: str) -> _Result[Path[Rel, File]]:  #164 (line in Coconut source)
    if not F.isAbsolute(path) and _is_file(path) and _is_file(_file(path)):  #165 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_file(path)))  #165 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #165 (line in Coconut source)
        InvalidRelFile(path))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rel_file)  #164 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _throwing(result: _Result[T.Any]) -> T.Any:  #170 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, result)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing)  #170 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def parseAbsDir(path: str) -> T.Any:  #173 (line in Coconut source)
    """parseAbsDir :: MonadThrow m => FilePath -> m (Path Abs Dir)"""  #174 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_abs_dir(path))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAbsDir)  #173 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def parseRelDir(path: str) -> T.Any:  #178 (line in Coconut source)
    """parseRelDir :: MonadThrow m => FilePath -> m (Path Rel Dir)"""  #179 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_rel_dir(path))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRelDir)  #178 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def parseAbsFile(path: str) -> T.Any:  #183 (line in Coconut source)
    """parseAbsFile :: MonadThrow m => FilePath -> m (Path Abs File)"""  #184 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_abs_file(path))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAbsFile)  #183 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def parseRelFile(path: str) -> T.Any:  #188 (line in Coconut source)
    """parseRelFile :: MonadThrow m => FilePath -> m (Path Rel File)"""  #189 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_rel_file(path))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRelFile)  #188 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def absdir(path: str) -> Path[Abs, Dir]:  #193 (line in Coconut source)
    """[absdir|/home/ann|] :: Path Abs Dir -- a path that's known to be right, or else a PathException"""  #194 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _abs_dir(path))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absdir)  #193 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def reldir(path: str) -> Path[Rel, Dir]:  #198 (line in Coconut source)
    """[reldir|src/lib|] :: Path Rel Dir"""  #199 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _rel_dir(path))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reldir)  #198 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def absfile(path: str) -> Path[Abs, File]:  #203 (line in Coconut source)
    """[absfile|/etc/hosts|] :: Path Abs File"""  #204 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _abs_file(path))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absfile)  #203 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def relfile(path: str) -> Path[Rel, File]:  #208 (line in Coconut source)
    """[relfile|notes.md|] :: Path Rel File"""  #209 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _rel_file(path))  #210 (line in Coconut source)


#: mkAbsDir, mkRelDir, mkAbsFile, mkRelFile :: FilePath -> Q Exp
if not TYPE_CHECKING: _coconut_lazy_annotate_def(relfile)  #208 (line in Coconut source)


mkAbsDir = absdir  #214 (line in Coconut source)
mkRelDir = reldir  #215 (line in Coconut source)
mkAbsFile = absfile  #216 (line in Coconut source)
mkRelFile = relfile  #217 (line in Coconut source)


# Using them:




_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #226 (line in Coconut source)
_coconut_typevar_T__1 = _coconut.typing.TypeVar("_coconut_typevar_T__1", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def _coconut_op_U3c_U2f_U3e(directory: Path[_coconut_typevar_B_1, Dir], path: Path[Rel, _coconut_typevar_T__1]) -> Path[_coconut_typevar_B_1, _coconut_typevar_T__1]:  #226 (line in Coconut source)
    """(</>) :: Path b Dir -> Path Rel t -> Path b t"""  #227 (line in Coconut source)
    return _coconut_tail_call_of(Path)(directory.path + path.path)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U3e)  #226 (line in Coconut source)


def toFilePath(path: Path[T.Any, T.Any]) -> str:  #231 (line in Coconut source)
    """toFilePath :: Path b t -> FilePath"""  #232 (line in Coconut source)
    return str(path)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFilePath)  #231 (line in Coconut source)


def fromAbsDir(path: Path[Abs, Dir]) -> str:  #236 (line in Coconut source)
    """fromAbsDir :: Path Abs Dir -> FilePath"""  #237 (line in Coconut source)
    return str(path)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAbsDir)  #236 (line in Coconut source)


def fromRelDir(path: Path[Rel, Dir]) -> str:  #241 (line in Coconut source)
    """fromRelDir :: Path Rel Dir -> FilePath"""  #242 (line in Coconut source)
    return str(path)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRelDir)  #241 (line in Coconut source)


def fromAbsFile(path: Path[Abs, File]) -> str:  #246 (line in Coconut source)
    """fromAbsFile :: Path Abs File -> FilePath"""  #247 (line in Coconut source)
    return str(path)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAbsFile)  #246 (line in Coconut source)


def fromRelFile(path: Path[Rel, File]) -> str:  #251 (line in Coconut source)
    """fromRelFile :: Path Rel File -> FilePath"""  #252 (line in Coconut source)
    return str(path)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRelFile)  #251 (line in Coconut source)


_coconut_typevar_T__2 = _coconut.typing.TypeVar("_coconut_typevar_T__2", infer_variance=True)  #256 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def _strip_prefix(directory: Path[T.Any, Dir], path: Path[T.Any, _coconut_typevar_T__2]) -> _Result[Path[Rel, _coconut_typevar_T__2]]:  #256 (line in Coconut source)
    if (path.path.startswith(directory.path) and path.path != directory.path):  #258 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(path.path[len(directory.path):]))  #257 (line in Coconut source)
    return _coconut_tail_call_of(Left)(NotAProperPrefix(directory.path, path.path))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strip_prefix)  #256 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def stripProperPrefix(directory: Path[T.Any, Dir], path: Path[T.Any, T.Any]) -> T.Any:  #262 (line in Coconut source)
    """stripProperPrefix :: MonadThrow m => Path b Dir -> Path b t -> m (Path Rel t) -- the path from a directory"""  #263 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_strip_prefix(directory, path))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripProperPrefix)  #262 (line in Coconut source)


def isProperPrefixOf(directory: Path[T.Any, Dir], path: Path[T.Any, T.Any]) -> bool:  #267 (line in Coconut source)
    """isProperPrefixOf :: Path b Dir -> Path b t -> Bool"""  #268 (line in Coconut source)
    return (isinstance)(_strip_prefix(directory, path), Right)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperPrefixOf)  #267 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def replaceProperPrefix(source: Path[T.Any, Dir], target: Path[T.Any, Dir], path: Path[T.Any, T.Any]) -> T.Any:  #272 (line in Coconut source)
    """replaceProperPrefix :: MonadThrow m => Path b Dir -> Path b' Dir -> Path b t -> m (Path b' t)"""  #273 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_strip_prefix(source, path).__fmap__(lambda rest: (_coconut_op_U3c_U2f_U3e)(target, rest)))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceProperPrefix)  #272 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def parent(path: Path[_coconut_typevar_B_2, T.Any]) -> Path[_coconut_typevar_B_2, Dir]:  #277 (line in Coconut source)
    """parent :: Path b t -> Path b Dir -- of the root, itself"""  #278 (line in Coconut source)
    _coconut_case_match_to_0 = path.path  #279 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #280 (line in Coconut source)
    if TYPE_CHECKING:  #280 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #280 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #280 (line in Coconut source)
        p = _coconut_sentinel  #280 (line in Coconut source)
    _coconut_match_set_name_p = _coconut_case_match_to_0  #280 (line in Coconut source)
    _coconut_case_match_check_0 = True  #280 (line in Coconut source)
    if _coconut_case_match_check_0:  #280 (line in Coconut source)
        p = _coconut_match_set_name_p  #280 (line in Coconut source)
    if _coconut_case_match_check_0 and not (not p or F.isDrive(p)):  #280 (line in Coconut source)
        _coconut_case_match_check_0 = False  #280 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            assert not p or F.isDrive(p)  #280 (line in Coconut source)
        return _coconut_tail_call_of(Path)(p)  #280 (line in Coconut source)
    if TYPE_CHECKING:  #281 (line in Coconut source)
        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #281 (line in Coconut source)
    p = _coconut_case_match_to_0  #281 (line in Coconut source)
    return _coconut_tail_call_of(Path)(_directory(F.takeDirectory(F.dropTrailingPathSeparator(p))))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parent)  #277 (line in Coconut source)


_coconut_typevar_T__3 = _coconut.typing.TypeVar("_coconut_typevar_T__3", infer_variance=True)  #284 (line in Coconut source)

def splitDrive(path: Path[Abs, _coconut_typevar_T__3]) -> (_coconut.typing.Tuple[Path[Abs, Dir], Maybe[Path[Rel, _coconut_typevar_T__3]]]):  #284 (line in Coconut source)
    """splitDrive :: Path Abs t -> (Path Abs Dir, Maybe (Path Rel t))"""  #285 (line in Coconut source)
    _coconut_where_drive_0, _coconut_where_rest_0 = F.splitDrive(path.path)  #287 (line in Coconut source)


    return (Path(_coconut_where_drive_0), Just(Path(_coconut_where_rest_0)) if _coconut_where_rest_0 else nothing)  #286 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitDrive)  #284 (line in Coconut source)


def takeDrive(path: Path[Abs, T.Any]) -> Path[Abs, Dir]:  #290 (line in Coconut source)
    """takeDrive :: Path Abs t -> Path Abs Dir"""  #291 (line in Coconut source)
    return splitDrive(path)[0]  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDrive)  #290 (line in Coconut source)


_coconut_typevar_T__4 = _coconut.typing.TypeVar("_coconut_typevar_T__4", infer_variance=True)  #295 (line in Coconut source)

def dropDrive(path: Path[Abs, _coconut_typevar_T__4]) -> Maybe[Path[Rel, _coconut_typevar_T__4]]:  #295 (line in Coconut source)
    """dropDrive :: Path Abs t -> Maybe (Path Rel t)"""  #296 (line in Coconut source)
    return splitDrive(path)[1]  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropDrive)  #295 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def isDrive(path: Path[Abs, Dir]) -> bool:  #300 (line in Coconut source)
    """isDrive :: Path Abs Dir -> Bool"""  #301 (line in Coconut source)
    return _coconut_tail_call_of(F.isDrive)(path.path)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDrive)  #300 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def filename(path: Path[T.Any, File]) -> Path[Rel, File]:  #305 (line in Coconut source)
    """filename :: Path b File -> Path Rel File"""  #306 (line in Coconut source)
    return _coconut_tail_call_of(Path)(F.takeFileName(path.path))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filename)  #305 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def dirname(path: Path[T.Any, Dir]) -> Path[Rel, Dir]:  #310 (line in Coconut source)
    """dirname :: Path b Dir -> Path Rel Dir -- its last part"""  #311 (line in Coconut source)
    return _coconut_tail_call_of(Path)("" if not path.path or F.isDrive(path.path) else F.splitPath(path.path)[-1])  #312 (line in Coconut source)


# Extensions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dirname)  #310 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def _split_extension(path: Path[_coconut_typevar_B_3, File]) -> _Result[(_coconut.typing.Tuple[Path[_coconut_typevar_B_3, File], str])]:  #318 (line in Coconut source)
# (dots at the end of a name belong to its extension, and ones at the start don't count)
    directory, name = F.splitFileName(path.path)  #320 (line in Coconut source)
    core = name.rstrip(".")  #321 (line in Coconut source)
    stem, dot, extension = core.rpartition(".")  #322 (line in Coconut source)
    if not dot or not extension or stem in ("", ".", ".."):  #323 (line in Coconut source)
        return _coconut_tail_call_of(Left)(HasNoExtension(path.path))  #324 (line in Coconut source)
    return _coconut_tail_call_of(Right)((Path((directory if directory != _REL_ROOT else "") + stem), "." + extension + name[len(core):]))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_extension)  #318 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def splitExtension(path: Path[T.Any, File]) -> T.Any:  #328 (line in Coconut source)
    """
    splitExtension :: MonadThrow m => Path b File -> m (Path b File, String)
    -- the last extension, with its dot; it's always addExtension's inverse
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_split_extension(path))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtension)  #328 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def fileExtension(path: Path[T.Any, File]) -> T.Any:  #336 (line in Coconut source)
    """fileExtension :: MonadThrow m => Path b File -> m String"""  #337 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_split_extension(path).__fmap__(_coconut.operator.itemgetter((1))))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileExtension)  #336 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def _with_extension(extension: str, path: Path[_coconut_typevar_B_4, File]) -> _Result[Path[_coconut_typevar_B_4, File]]:  #341 (line in Coconut source)
    core = extension[1:].rstrip(".")  #342 (line in Coconut source)
    valid = (  #343 (line in Coconut source)
        extension.startswith(".")  #344 (line in Coconut source)
        and core  #345 (line in Coconut source)
        and "." not in core  #346 (line in Coconut source)
        and not any(map(F.isPathSeparator, extension))  #347 (line in Coconut source)
        and (isinstance)(_rel_file(extension), Right))  #348 (line in Coconut source)
    if valid:  #350 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(path.path + extension))  #350 (line in Coconut source)
    return _coconut_tail_call_of(Left)(InvalidExtension(extension))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_extension)  #341 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def addExtension(extension: str, path: Path[T.Any, File]) -> T.Any:  #353 (line in Coconut source)
    """addExtension :: MonadThrow m => String -> Path b File -> m (Path b File) -- addExtension(".gz", path)"""  #354 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_with_extension(extension, path))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExtension)  #353 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def replaceExtension(extension: str, path: Path[T.Any, File]) -> T.Any:  #358 (line in Coconut source)
    """replaceExtension :: MonadThrow m => String -> Path b File -> m (Path b File) -- or adds one if there isn't any"""  #359 (line in Coconut source)
    return _coconut_tail_call_of(addExtension)(extension, either(const(path), _coconut.operator.itemgetter((0)), _split_extension(path)))  #360 (line in Coconut source)


# Either kind:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceExtension)  #358 (line in Coconut source)


_coconut_typevar_T__5 = _coconut.typing.TypeVar("_coconut_typevar_T__5", infer_variance=True)  #366 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_SomeBase: 'SomeBase[_coconut.typing.Any]'  #366 (line in Coconut source)
class _coconut_union_SomeBase(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_T__5]):  #366 (line in Coconut source)
    """data SomeBase t = Abs (Path Abs t) | Rel (Path Rel t) -- SomeAbs and SomeRel here"""  #367 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    if TYPE_CHECKING:  #366 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SomeBase[_coconut.typing.Any]], ...]]'  #366 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SomeBase[_coconut.typing.Any]]]'  #366 (line in Coconut source)
    else:  #366 (line in Coconut source)
        _coconut_union_variants = ('SomeAbs', 'SomeRel')  #366 (line in Coconut source)

    def __fspath__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #371 (line in Coconut source)
        return str(self.path)  #371 (line in Coconut source)


    def __str__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #373 (line in Coconut source)
        return str(self.path)  #373 (line in Coconut source)


    @_coconut_tco  #375 (line in Coconut source)
    def __show__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #375 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.path)  #375 (line in Coconut source)


    def __toJSONKey__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #377 (line in Coconut source)
        return str(self)  #377 (line in Coconut source)


    @_coconut_tco  #379 (line in Coconut source)
    def __toJSON__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #379 (line in Coconut source)
        return _coconut_tail_call_of(self.path.__toJSON__)()  #379 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #366 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SomeBase'))(_coconut_union_SomeBase)  #366 (line in Coconut source)
if TYPE_CHECKING:  #368 (line in Coconut source)
    class _coconut_data_fields_SomeAbs(_coconut.typing.Tuple['Path[Abs, _coconut_typevar_T__5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_T__5]):  #368 (line in Coconut source)
        __match_args__ = ('path',)  #368 (line in Coconut source)
        def __new__(cls, path: 'Path[Abs, _coconut_typevar_T__5]'):  #368 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #368 (line in Coconut source)
        @_coconut.property  #368 (line in Coconut source)
        def path(self) -> 'Path[Abs, _coconut_typevar_T__5]':  #368 (line in Coconut source)
            raise _coconut.NotImplementedError()  #368 (line in Coconut source)
else:  #368 (line in Coconut source)
    class _coconut_data_fields_SomeAbs(_coconut.typing.NamedTuple("SomeAbs", [("path", 'Path[Abs, _coconut_typevar_T__5]')]), _coconut.typing.Generic[_coconut_typevar_T__5]):  #368 (line in Coconut source)
        __slots__ = ()  #368 (line in Coconut source)
class SomeAbs(_coconut_union_SomeBase[_coconut_typevar_T__5], _coconut_data_fields_SomeAbs[_coconut_typevar_T__5], _coconut.union_variant):  #368 (line in Coconut source)
    __slots__ = ()  #368 (line in Coconut source)
    _coconut_is_data = True  #368 (line in Coconut source)
    __match_args__ = ('path',)  #368 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #368 (line in Coconut source)
    def __eq__(self, other):  #368 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #368 (line in Coconut source)
    def __hash__(self):  #368 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        path: Path[Abs, _coconut_typevar_T__5]  #368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #368 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #368 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #368 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #368 (line in Coconut source)
if TYPE_CHECKING:  #369 (line in Coconut source)
    class _coconut_data_fields_SomeRel(_coconut.typing.Tuple['Path[Rel, _coconut_typevar_T__5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_T__5]):  #369 (line in Coconut source)
        __match_args__ = ('path',)  #369 (line in Coconut source)
        def __new__(cls, path: 'Path[Rel, _coconut_typevar_T__5]'):  #369 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #369 (line in Coconut source)
        @_coconut.property  #369 (line in Coconut source)
        def path(self) -> 'Path[Rel, _coconut_typevar_T__5]':  #369 (line in Coconut source)
            raise _coconut.NotImplementedError()  #369 (line in Coconut source)
else:  #369 (line in Coconut source)
    class _coconut_data_fields_SomeRel(_coconut.typing.NamedTuple("SomeRel", [("path", 'Path[Rel, _coconut_typevar_T__5]')]), _coconut.typing.Generic[_coconut_typevar_T__5]):  #369 (line in Coconut source)
        __slots__ = ()  #369 (line in Coconut source)
class SomeRel(_coconut_union_SomeBase[_coconut_typevar_T__5], _coconut_data_fields_SomeRel[_coconut_typevar_T__5], _coconut.union_variant):  #369 (line in Coconut source)
    __slots__ = ()  #369 (line in Coconut source)
    _coconut_is_data = True  #369 (line in Coconut source)
    __match_args__ = ('path',)  #369 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #369 (line in Coconut source)
    def __eq__(self, other):  #369 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #369 (line in Coconut source)
    def __hash__(self):  #369 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #369 (line in Coconut source)
    if not TYPE_CHECKING:  #369 (line in Coconut source)
        path: Path[Rel, _coconut_typevar_T__5]  #369 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #369 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #369 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #369 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #369 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #369 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #369 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #369 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #369 (line in Coconut source)
if TYPE_CHECKING:  #366 (line in Coconut source)
    SomeBase = _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]  #366 (line in Coconut source)
else:  #366 (line in Coconut source)
    _coconut_union_SomeBase.__union_variants__ = (SomeAbs, SomeRel)  #366 (line in Coconut source)
    _coconut_union_SomeBase.__union__ = _coconut_union_SomeBase  #366 (line in Coconut source)
    SomeBase = _coconut_union_SomeBase  #366 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #382 (line in Coconut source)
def prjSomeBase(func: _coconut.typing.Callable[[Path[T.Any, T.Any]], _coconut_typevar_A_1], path: SomeBase[T.Any]) -> _coconut_typevar_A_1:  #382 (line in Coconut source)
    """prjSomeBase :: (forall b. Path b t -> a) -> SomeBase t -> a"""  #383 (line in Coconut source)
    return _coconut_tail_call_of(func)(path.path)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prjSomeBase)  #382 (line in Coconut source)


def mapSomeBase(func: _coconut.typing.Callable[[Path[T.Any, T.Any]], Path[T.Any, T.Any]], path: SomeBase[T.Any]) -> SomeBase[T.Any]:  #387 (line in Coconut source)
    """mapSomeBase :: (forall b. Path b t -> Path b t') -> SomeBase t -> SomeBase t'"""  #388 (line in Coconut source)
    _coconut_case_match_to_1 = path  #389 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #390 (line in Coconut source)
    if TYPE_CHECKING:  #390 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #390 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #390 (line in Coconut source)
        p = _coconut_sentinel  #390 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, SomeAbs):  #390 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is SomeAbs and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, SomeAbs, 'SomeAbs', 1)  #390 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #390 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_0[0]  #390 (line in Coconut source)
            _coconut_case_match_check_1 = True  #390 (line in Coconut source)
    if _coconut_case_match_check_1:  #390 (line in Coconut source)
        p = _coconut_match_set_name_p  #390 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #390 (line in Coconut source)
        return SomeAbs(func(p))  #390 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #391 (line in Coconut source)
        if TYPE_CHECKING:  #391 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #391 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #391 (line in Coconut source)
            p = _coconut_sentinel  #391 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, SomeRel):  #391 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is SomeRel and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, SomeRel, 'SomeRel', 1)  #391 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #391 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_1[0]  #391 (line in Coconut source)
                _coconut_case_match_check_1 = True  #391 (line in Coconut source)
        if _coconut_case_match_check_1:  #391 (line in Coconut source)
            p = _coconut_match_set_name_p  #391 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #391 (line in Coconut source)
            return SomeRel(func(p))  #391 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #389 (line in Coconut source)
        if TYPE_CHECKING:  #389 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #389 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, SomeAbs) or _coconut.isinstance(_coconut_case_match_to_1, SomeRel):  #389 (line in Coconut source)
                _coconut.match_already_handled()  #389 (line in Coconut source)
            else:  #389 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #389 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #389 (line in Coconut source)

    raise _coconut_MatchError('match path:', _coconut_case_match_to_1)  #389 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSomeBase)  #387 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def _either_base(absolute: _Result[T.Any], relative: _Result[T.Any], problem: PathException) -> T.Any:  #394 (line in Coconut source)
    _coconut_case_match_to_2 = (absolute, relative)  #395 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #396 (line in Coconut source)
    if TYPE_CHECKING:  #396 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #396 (line in Coconut source)
        _coconut_match_set_name_path = _coconut_sentinel  #396 (line in Coconut source)
        path = _coconut_sentinel  #396 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #396 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_case_match_to_2[0]  #396 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_2, Right):  #396 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #396 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #396 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_3[0]  #396 (line in Coconut source)
                _coconut_case_match_check_2 = True  #396 (line in Coconut source)
    if _coconut_case_match_check_2:  #396 (line in Coconut source)
        path = _coconut_match_set_name_path  #396 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #396 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(path), _) = pure(SomeAbs(path))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #396 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #396 (line in Coconut source)
        return _coconut_tail_call_of(pure)(SomeAbs(path))  #396 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #397 (line in Coconut source)
        if TYPE_CHECKING:  #397 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #397 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_sentinel  #397 (line in Coconut source)
            path = _coconut_sentinel  #397 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #397 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_2[1]  #397 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_4, Right):  #397 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #397 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #397 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_5[0]  #397 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #397 (line in Coconut source)
        if _coconut_case_match_check_2:  #397 (line in Coconut source)
            path = _coconut_match_set_name_path  #397 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #397 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Right(path)) = pure(SomeRel(path))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #397 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #397 (line in Coconut source)
            return _coconut_tail_call_of(pure)(SomeRel(path))  #397 (line in Coconut source)
    return _coconut_tail_call_of(throwM)(problem)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_base)  #394 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def parseSomeDir(path: str) -> T.Any:  #401 (line in Coconut source)
    """parseSomeDir :: MonadThrow m => FilePath -> m (SomeBase Dir)"""  #402 (line in Coconut source)
    return _coconut_tail_call_of(_either_base)(_abs_dir(path), _rel_dir(path), InvalidDir(path))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSomeDir)  #401 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def parseSomeFile(path: str) -> T.Any:  #406 (line in Coconut source)
    """parseSomeFile :: MonadThrow m => FilePath -> m (SomeBase File)"""  #407 (line in Coconut source)
    return _coconut_tail_call_of(_either_base)(_abs_file(path), _rel_file(path), InvalidFile(path))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSomeFile)  #406 (line in Coconut source)


def fromSomeDir(path: SomeBase[Dir]) -> str:  #411 (line in Coconut source)
    """fromSomeDir :: SomeBase Dir -> FilePath"""  #412 (line in Coconut source)
    return str(path)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSomeDir)  #411 (line in Coconut source)


def fromSomeFile(path: SomeBase[File]) -> str:  #416 (line in Coconut source)
    """fromSomeFile :: SomeBase File -> FilePath"""  #417 (line in Coconut source)
    return str(path)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSomeFile)  #416 (line in Coconut source)


__all__ = [  #421 (line in Coconut source)
    "Path",  #422 (line in Coconut source)
    "Abs",  #423 (line in Coconut source)
    "Rel",  #424 (line in Coconut source)
    "File",  #425 (line in Coconut source)
    "Dir",  #426 (line in Coconut source)
    "PathException",  #427 (line in Coconut source)
    "InvalidAbsDir",  #428 (line in Coconut source)
    "InvalidRelDir",  #429 (line in Coconut source)
    "InvalidAbsFile",  #430 (line in Coconut source)
    "InvalidRelFile",  #431 (line in Coconut source)
    "InvalidFile",  #432 (line in Coconut source)
    "InvalidDir",  #433 (line in Coconut source)
    "NotAProperPrefix",  #434 (line in Coconut source)
    "HasNoExtension",  #435 (line in Coconut source)
    "InvalidExtension",  #436 (line in Coconut source)
    "parseAbsDir",  #437 (line in Coconut source)
    "parseRelDir",  #438 (line in Coconut source)
    "parseAbsFile",  #439 (line in Coconut source)
    "parseRelFile",  #440 (line in Coconut source)
    "absdir",  #441 (line in Coconut source)
    "reldir",  #442 (line in Coconut source)
    "absfile",  #443 (line in Coconut source)
    "relfile",  #444 (line in Coconut source)
    "mkAbsDir",  #445 (line in Coconut source)
    "mkRelDir",  #446 (line in Coconut source)
    "mkAbsFile",  #447 (line in Coconut source)
    "mkRelFile",  #448 (line in Coconut source)
    "toFilePath",  #449 (line in Coconut source)
    "fromAbsDir",  #450 (line in Coconut source)
    "fromRelDir",  #451 (line in Coconut source)
    "fromAbsFile",  #452 (line in Coconut source)
    "fromRelFile",  #453 (line in Coconut source)
    "stripProperPrefix",  #454 (line in Coconut source)
    "isProperPrefixOf",  #455 (line in Coconut source)
    "replaceProperPrefix",  #456 (line in Coconut source)
    "parent",  #457 (line in Coconut source)
    "splitDrive",  #458 (line in Coconut source)
    "takeDrive",  #459 (line in Coconut source)
    "dropDrive",  #460 (line in Coconut source)
    "isDrive",  #461 (line in Coconut source)
    "filename",  #462 (line in Coconut source)
    "dirname",  #463 (line in Coconut source)
    "splitExtension",  #464 (line in Coconut source)
    "fileExtension",  #465 (line in Coconut source)
    "addExtension",  #466 (line in Coconut source)
    "replaceExtension",  #467 (line in Coconut source)
    "SomeBase",  #468 (line in Coconut source)
    "prjSomeBase",  #469 (line in Coconut source)
    "mapSomeBase",  #470 (line in Coconut source)
    "parseSomeDir",  #471 (line in Coconut source)
    "parseSomeFile",  #472 (line in Coconut source)
    "fromSomeDir",  #473 (line in Coconut source)
    "fromSomeFile",  #474 (line in Coconut source)
    "SomeAbs",  #475 (line in Coconut source)
    "SomeRel", "_coconut_op_U3c_U2f_U3e"]  #476 (line in Coconut source)
