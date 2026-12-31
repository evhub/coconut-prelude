#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23cb9fbf

# Compiled with Coconut version 3.4.0-post_dev120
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
    _coconut_header_info = ('3.4.0-post_dev120', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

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
        return (type(self) is type(other) and self.args == other.args)  #48 (line in Coconut source)


    def __hash__(self) -> int:  #51 (line in Coconut source)
        return hash((type(self), self.args))  #51 (line in Coconut source)


    def __str__(self) -> str:  #53 (line in Coconut source)
        return " ".join([type(self).__name__, *map(show, self.args)])  #53 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #53 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)

class InvalidAbsDir(PathException): pass  #56 (line in Coconut source)
class InvalidRelDir(PathException): pass  #57 (line in Coconut source)
class InvalidAbsFile(PathException): pass  #58 (line in Coconut source)
class InvalidRelFile(PathException): pass  #59 (line in Coconut source)
class InvalidFile(PathException): pass  #60 (line in Coconut source)
class InvalidDir(PathException): pass  #61 (line in Coconut source)
class NotAProperPrefix(PathException): pass  #62 (line in Coconut source)
class HasNoExtension(PathException): pass  #63 (line in Coconut source)


class InvalidExtension(PathException):  #66 (line in Coconut source)
    def __str__(self) -> str:  #67 (line in Coconut source)
        return (f"Invalid extension [{self.args[0]}]. A valid extension starts with a '.' followed by one or more "  #68 (line in Coconut source)
            + "characters other than '.', and it must be a valid filename, notably it cannot include a path separator.")  #69 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #67 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #67 (line in Coconut source)

_REL_ROOT = "." + F.pathSeparator  #73 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    _Result = _coconut.TypeAliasType("_Result", 'Either[PathException, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    _Result = _coconut_type_alias('_Result', 'Either[PathException, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #75 (line in Coconut source)



_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_T__0 = _coconut.typing.TypeVar("_coconut_typevar_T__0", infer_variance=True)  #79 (line in Coconut source)
if TYPE_CHECKING:  #79 (line in Coconut source)
    class _coconut_data_fields_Path(_coconut.data_own.lt, _coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_T__0]):  #79 (line in Coconut source)
        __match_args__ = ('path',)  #79 (line in Coconut source)
        def __new__(cls, path: 'str') -> 'Path[_coconut.typing.Any, _coconut.typing.Any]':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def path(self) -> 'str':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    class _coconut_data_fields_Path(_coconut.NamedTuple("Path", [("path", 'str')]), _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_T__0]):  #79 (line in Coconut source)
        __slots__ = ()  #79 (line in Coconut source)
@derive_data_methods  #78 (line in Coconut source)
class Path(_coconut_data_fields_Path[_coconut_typevar_B_0, _coconut_typevar_T__0], _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_T__0]):  #79 (line in Coconut source)
    """
    newtype Path b t = Path FilePath -- b is Abs or Rel, and t is File or Dir
    instance ToJSON (Path b t); instance FromJSON (Path b t); …
    """  #83 (line in Coconut source)

    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('path',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        path: str  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

    def __fspath__(self) -> str:  #85 (line in Coconut source)
        return self.path or _REL_ROOT  #85 (line in Coconut source)


    def __str__(self) -> str:  #87 (line in Coconut source)
        return self.path or _REL_ROOT  #87 (line in Coconut source)


    def __repr__(self) -> str:  #89 (line in Coconut source)
        return f"<Path {str(self)!r}>"  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def __show__(self) -> str:  #91 (line in Coconut source)
        return _coconut_tail_call_of(show)(str(self))  #91 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #93 (line in Coconut source)
        return (self.path < other.path if (isinstance)(other, Path) else NotImplemented)  #94 (line in Coconut source)


    def __toJSONKey__(self) -> str:  #97 (line in Coconut source)
        return str(self)  #97 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #99 (line in Coconut source)
        from prelude.Data.Aeson import String  #100 (line in Coconut source)

        return _coconut_tail_call_of(String)(str(self))  #102 (line in Coconut source)


    @staticmethod  #104 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def __parseJSON__(value: T.Any, base: T.Any=T.Any, kind: T.Any=T.Any) -> T.Any:  #105 (line in Coconut source)
        """A Path[Abs, File], and so on."""  #106 (line in Coconut source)
        from prelude.Data.Aeson import withText  #107 (line in Coconut source)

        return _coconut_tail_call_of(withText)("Path", _coconut_partial(_fromJSON, base, kind), value)  #109 (line in Coconut source)


    @staticmethod  #111 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def __fromJSONKey__(  #112 (line in Coconut source)
        key: str,  #113 (line in Coconut source)
        base: T.Any=T.Any,  #114 (line in Coconut source)
        kind: T.Any=T.Any  #115 (line in Coconut source)
        ) -> T.Any:  #116 (line in Coconut source)
        return _coconut_tail_call_of(_fromJSON)(base, kind, key)  #116 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #112 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def _fromJSON(base: T.Any, kind: T.Any, text: str) -> T.Any:  #119 (line in Coconut source)
    parsers = {  #120 (line in Coconut source)
        (Abs, Dir): _abs_dir,  #121 (line in Coconut source)
        (Rel, Dir): _rel_dir,  #122 (line in Coconut source)
        (Abs, File): _abs_file,  #123 (line in Coconut source)
        (Rel, File): _rel_file}  #124 (line in Coconut source)
    if (base, kind) not in parsers:  #126 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #127 (line in Coconut source)
            "Path: the type has to say what kind of path it is, such as Path[Abs, File]")  #128 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda err: Left(str(err)), Right, parsers[base, kind](text))  #130 (line in Coconut source)


# Making them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fromJSON)  #119 (line in Coconut source)


def _has_parent(path: str) -> bool:  #136 (line in Coconut source)
    return ".." in path.split(F.pathSeparator)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_parent)  #136 (line in Coconut source)


def _single_lead(path: str) -> str:  #139 (line in Coconut source)
    return (F.pathSeparator + path.lstrip(F.pathSeparator)  #140 (line in Coconut source)
        if path.startswith(F.pathSeparator)  #141 (line in Coconut source)
        else path)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single_lead)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _file(path: str) -> str:  #146 (line in Coconut source)
    return _coconut_tail_call_of(_single_lead)(F.normalise(path))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file)  #146 (line in Coconut source)


def _directory(path: str) -> str:  #149 (line in Coconut source)
    _coconut_where_ended_0 = F.addTrailingPathSeparator(_file(path))  #151 (line in Coconut source)


    return "" if _coconut_where_ended_0 == _REL_ROOT else _coconut_where_ended_0  #150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directory)  #149 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _abs_dir(path: str) -> _Result[Path[Abs, Dir]]:  #154 (line in Coconut source)
    if (F.isAbsolute(path) and not _has_parent(path) and F.isValid(path)):  #156 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_directory(path)))  #155 (line in Coconut source)
    return _coconut_tail_call_of(Left)(InvalidAbsDir(path))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abs_dir)  #154 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _rel_dir(path: str) -> _Result[Path[Rel, Dir]]:  #160 (line in Coconut source)
    if (path and not F.isAbsolute(path) and not _has_parent(path) and F.isValid(path)):  #162 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_directory(path)))  #161 (line in Coconut source)
    return _coconut_tail_call_of(Left)(InvalidRelDir(path))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rel_dir)  #160 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _is_file(path: str) -> bool:  #166 (line in Coconut source)
    if not (path not in ("", ".")):  #167 (line in Coconut source)
        return False  #167 (line in Coconut source)
    if F.hasTrailingPathSeparator(path):  #168 (line in Coconut source)
        return False  #168 (line in Coconut source)
    if _has_parent(path):  #169 (line in Coconut source)
        return False  #169 (line in Coconut source)
    return _coconut_tail_call_of(F.isValid)(path)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_file)  #166 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def _abs_file(path: str) -> _Result[Path[Abs, File]]:  #174 (line in Coconut source)
    if F.isAbsolute(path) and _is_file(path) and _is_file(_file(path)):  #175 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_file(path)))  #175 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #175 (line in Coconut source)
        InvalidAbsFile(path))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abs_file)  #174 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _rel_file(path: str) -> _Result[Path[Rel, File]]:  #180 (line in Coconut source)
    if not F.isAbsolute(path) and _is_file(path) and _is_file(_file(path)):  #181 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_file(path)))  #181 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #181 (line in Coconut source)
        InvalidRelFile(path))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rel_file)  #180 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _throwing(result: _Result[T.Any]) -> T.Any:  #186 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, result)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing)  #186 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def parseAbsDir(path: str) -> T.Any:  #189 (line in Coconut source)
    """parseAbsDir :: MonadThrow m => FilePath -> m (Path Abs Dir)"""  #190 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_abs_dir(path))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAbsDir)  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def parseRelDir(path: str) -> T.Any:  #194 (line in Coconut source)
    """parseRelDir :: MonadThrow m => FilePath -> m (Path Rel Dir)"""  #195 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_rel_dir(path))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRelDir)  #194 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def parseAbsFile(path: str) -> T.Any:  #199 (line in Coconut source)
    """parseAbsFile :: MonadThrow m => FilePath -> m (Path Abs File)"""  #200 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_abs_file(path))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAbsFile)  #199 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def parseRelFile(path: str) -> T.Any:  #204 (line in Coconut source)
    """parseRelFile :: MonadThrow m => FilePath -> m (Path Rel File)"""  #205 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_rel_file(path))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRelFile)  #204 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def absdir(path: str) -> Path[Abs, Dir]:  #209 (line in Coconut source)
    """[absdir|/home/ann|] :: Path Abs Dir -- a path that's known to be right, or else a PathException"""  #210 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _abs_dir(path))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absdir)  #209 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def reldir(path: str) -> Path[Rel, Dir]:  #214 (line in Coconut source)
    """[reldir|src/lib|] :: Path Rel Dir"""  #215 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _rel_dir(path))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reldir)  #214 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def absfile(path: str) -> Path[Abs, File]:  #219 (line in Coconut source)
    """[absfile|/etc/hosts|] :: Path Abs File"""  #220 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _abs_file(path))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absfile)  #219 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def relfile(path: str) -> Path[Rel, File]:  #224 (line in Coconut source)
    """[relfile|notes.md|] :: Path Rel File"""  #225 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _rel_file(path))  #226 (line in Coconut source)


#: mkAbsDir, mkRelDir, mkAbsFile, mkRelFile :: FilePath -> Q Exp
if not TYPE_CHECKING: _coconut_lazy_annotate_def(relfile)  #224 (line in Coconut source)


mkAbsDir = absdir  #230 (line in Coconut source)
mkRelDir = reldir  #231 (line in Coconut source)
mkAbsFile = absfile  #232 (line in Coconut source)
mkRelFile = relfile  #233 (line in Coconut source)


# Using them:




_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #242 (line in Coconut source)
_coconut_typevar_T__1 = _coconut.typing.TypeVar("_coconut_typevar_T__1", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def _coconut_op_U3c_U2f_U3e(directory: Path[_coconut_typevar_B_1, Dir], path: Path[Rel, _coconut_typevar_T__1]) -> Path[_coconut_typevar_B_1, _coconut_typevar_T__1]:  #242 (line in Coconut source)
    """(</>) :: Path b Dir -> Path Rel t -> Path b t"""  #243 (line in Coconut source)
    return _coconut_tail_call_of(Path)(directory.path + path.path)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U3e)  #242 (line in Coconut source)


def toFilePath(path: Path[T.Any, T.Any]) -> str:  #247 (line in Coconut source)
    """toFilePath :: Path b t -> FilePath"""  #248 (line in Coconut source)
    return str(path)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFilePath)  #247 (line in Coconut source)


def fromAbsDir(path: Path[Abs, Dir]) -> str:  #252 (line in Coconut source)
    """fromAbsDir :: Path Abs Dir -> FilePath"""  #253 (line in Coconut source)
    return str(path)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAbsDir)  #252 (line in Coconut source)


def fromRelDir(path: Path[Rel, Dir]) -> str:  #257 (line in Coconut source)
    """fromRelDir :: Path Rel Dir -> FilePath"""  #258 (line in Coconut source)
    return str(path)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRelDir)  #257 (line in Coconut source)


def fromAbsFile(path: Path[Abs, File]) -> str:  #262 (line in Coconut source)
    """fromAbsFile :: Path Abs File -> FilePath"""  #263 (line in Coconut source)
    return str(path)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAbsFile)  #262 (line in Coconut source)


def fromRelFile(path: Path[Rel, File]) -> str:  #267 (line in Coconut source)
    """fromRelFile :: Path Rel File -> FilePath"""  #268 (line in Coconut source)
    return str(path)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRelFile)  #267 (line in Coconut source)


_coconut_typevar_T__2 = _coconut.typing.TypeVar("_coconut_typevar_T__2", infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def _strip_prefix(  #272 (line in Coconut source)
    directory: Path[T.Any, Dir],  #273 (line in Coconut source)
    path: Path[T.Any, _coconut_typevar_T__2]  #274 (line in Coconut source)
    ) -> _Result[Path[Rel, _coconut_typevar_T__2]]:  #275 (line in Coconut source)
    if (path.path.startswith(directory.path) and path.path != directory.path):  #277 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(path.path[len(directory.path):]))  #276 (line in Coconut source)
    return _coconut_tail_call_of(Left)(NotAProperPrefix(directory.path, path.path))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strip_prefix)  #272 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def stripProperPrefix(directory: Path[T.Any, Dir], path: Path[T.Any, T.Any]) -> T.Any:  #281 (line in Coconut source)
    """stripProperPrefix :: MonadThrow m => Path b Dir -> Path b t -> m (Path Rel t) -- the path from a directory"""  #282 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_strip_prefix(directory, path))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripProperPrefix)  #281 (line in Coconut source)


def isProperPrefixOf(directory: Path[T.Any, Dir], path: Path[T.Any, T.Any]) -> bool:  #286 (line in Coconut source)
    """isProperPrefixOf :: Path b Dir -> Path b t -> Bool"""  #287 (line in Coconut source)
    return (isinstance)(_strip_prefix(directory, path), Right)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperPrefixOf)  #286 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def replaceProperPrefix(  #291 (line in Coconut source)
    source: Path[T.Any, Dir],  #292 (line in Coconut source)
    target: Path[T.Any, Dir],  #293 (line in Coconut source)
    path: Path[T.Any, T.Any]  #294 (line in Coconut source)
    ) -> T.Any:  #295 (line in Coconut source)
    """replaceProperPrefix :: MonadThrow m => Path b Dir -> Path b' Dir -> Path b t -> m (Path b' t)"""  #296 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_strip_prefix(source, path).__fmap__(lambda rest: (_coconut_op_U3c_U2f_U3e)(target, rest)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceProperPrefix)  #291 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #301 (line in Coconut source)
def parent(path: Path[_coconut_typevar_B_2, T.Any]) -> Path[_coconut_typevar_B_2, Dir]:  #300 (line in Coconut source)
    """parent :: Path b t -> Path b Dir -- of the root, itself"""  #301 (line in Coconut source)
    _coconut_case_match_to_0 = path.path  #302 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #303 (line in Coconut source)
    if TYPE_CHECKING:  #303 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #303 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #303 (line in Coconut source)
        p = _coconut_sentinel  #303 (line in Coconut source)
    _coconut_match_set_name_p = _coconut_case_match_to_0  #303 (line in Coconut source)
    _coconut_case_match_check_0 = True  #303 (line in Coconut source)
    if _coconut_case_match_check_0:  #303 (line in Coconut source)
        p = _coconut_match_set_name_p  #303 (line in Coconut source)
    if _coconut_case_match_check_0 and not (not p or F.isDrive(p)):  #303 (line in Coconut source)
        _coconut_case_match_check_0 = False  #303 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            assert not p or F.isDrive(p)  #303 (line in Coconut source)
        return _coconut_tail_call_of(Path)(p)  #303 (line in Coconut source)
    if TYPE_CHECKING:  #304 (line in Coconut source)
        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #304 (line in Coconut source)
    p = _coconut_case_match_to_0  #304 (line in Coconut source)
    return _coconut_tail_call_of(Path)(_directory(F.takeDirectory(F.dropTrailingPathSeparator(p))))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parent)  #300 (line in Coconut source)


_coconut_typevar_T__3 = _coconut.typing.TypeVar("_coconut_typevar_T__3", infer_variance=True)  #307 (line in Coconut source)

def splitDrive(path: Path[Abs, _coconut_typevar_T__3]) -> (_coconut.typing.Tuple[Path[Abs, Dir], Maybe[Path[Rel, _coconut_typevar_T__3]]]):  #307 (line in Coconut source)
    """splitDrive :: Path Abs t -> (Path Abs Dir, Maybe (Path Rel t))"""  #308 (line in Coconut source)
    _coconut_where_drive_0, _coconut_where_rest_0 = F.splitDrive(path.path)  #310 (line in Coconut source)


    return (Path(_coconut_where_drive_0), Just(Path(_coconut_where_rest_0)) if _coconut_where_rest_0 else nothing)  #309 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitDrive)  #307 (line in Coconut source)


def takeDrive(path: Path[Abs, T.Any]) -> Path[Abs, Dir]:  #313 (line in Coconut source)
    """takeDrive :: Path Abs t -> Path Abs Dir"""  #314 (line in Coconut source)
    return splitDrive(path)[0]  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDrive)  #313 (line in Coconut source)


_coconut_typevar_T__4 = _coconut.typing.TypeVar("_coconut_typevar_T__4", infer_variance=True)  #318 (line in Coconut source)

def dropDrive(path: Path[Abs, _coconut_typevar_T__4]) -> Maybe[Path[Rel, _coconut_typevar_T__4]]:  #318 (line in Coconut source)
    """dropDrive :: Path Abs t -> Maybe (Path Rel t)"""  #319 (line in Coconut source)
    return splitDrive(path)[1]  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropDrive)  #318 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def isDrive(path: Path[Abs, Dir]) -> bool:  #323 (line in Coconut source)
    """isDrive :: Path Abs Dir -> Bool"""  #324 (line in Coconut source)
    return _coconut_tail_call_of(F.isDrive)(path.path)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDrive)  #323 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def filename(path: Path[T.Any, File]) -> Path[Rel, File]:  #328 (line in Coconut source)
    """filename :: Path b File -> Path Rel File"""  #329 (line in Coconut source)
    return _coconut_tail_call_of(Path)(F.takeFileName(path.path))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filename)  #328 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def dirname(path: Path[T.Any, Dir]) -> Path[Rel, Dir]:  #333 (line in Coconut source)
    """dirname :: Path b Dir -> Path Rel Dir -- its last part"""  #334 (line in Coconut source)
    return _coconut_tail_call_of(Path)("" if not path.path or F.isDrive(path.path) else F.splitPath(path.path)[-1])  #335 (line in Coconut source)


# Extensions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dirname)  #333 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  # (dots at the end of a name belong to its extension, and ones at the start don't count)  #342 (line in Coconut source)
def _split_extension(path: Path[_coconut_typevar_B_3, File]) -> _Result[(_coconut.typing.Tuple[Path[_coconut_typevar_B_3, File], str])]:  #341 (line in Coconut source)

    directory, name = F.splitFileName(path.path)  #343 (line in Coconut source)
    core = name.rstrip(".")  #344 (line in Coconut source)
    stem, dot, extension = core.rpartition(".")  #345 (line in Coconut source)
    if not dot or not extension or stem in ("", ".", ".."):  #346 (line in Coconut source)
        return _coconut_tail_call_of(Left)(HasNoExtension(path.path))  #347 (line in Coconut source)
    return _coconut_tail_call_of(Right)((  #348 (line in Coconut source)
            Path((directory if directory != _REL_ROOT else "") + stem),  #350 (line in Coconut source)
            "." + extension + name[len(core):]))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_extension)  #341 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def splitExtension(path: Path[T.Any, File]) -> T.Any:  #356 (line in Coconut source)
    """
    splitExtension :: MonadThrow m => Path b File -> m (Path b File, String)
    -- the last extension, with its dot; it's always addExtension's inverse
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_split_extension(path))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtension)  #356 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def fileExtension(path: Path[T.Any, File]) -> T.Any:  #364 (line in Coconut source)
    """fileExtension :: MonadThrow m => Path b File -> m String"""  #365 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_split_extension(path).__fmap__(_coconut.operator.itemgetter((1))))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileExtension)  #364 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #370 (line in Coconut source)
def _with_extension(extension: str, path: Path[_coconut_typevar_B_4, File]) -> _Result[Path[_coconut_typevar_B_4, File]]:  #369 (line in Coconut source)
    core = extension[1:].rstrip(".")  #370 (line in Coconut source)
    valid = (  #371 (line in Coconut source)
        extension.startswith(".")  #372 (line in Coconut source)
        and core  #373 (line in Coconut source)
        and "." not in core  #374 (line in Coconut source)
        and not any(map(F.isPathSeparator, extension))  #375 (line in Coconut source)
        and (isinstance)(_rel_file(extension), Right))  #376 (line in Coconut source)
    if valid:  #380 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(path.path + extension))  #379 (line in Coconut source)
    return _coconut_tail_call_of(Left)(InvalidExtension(extension))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_extension)  #369 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def addExtension(extension: str, path: Path[T.Any, File]) -> T.Any:  #385 (line in Coconut source)
    """addExtension :: MonadThrow m => String -> Path b File -> m (Path b File) -- addExtension(".gz", path)"""  #386 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_with_extension(extension, path))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExtension)  #385 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def replaceExtension(extension: str, path: Path[T.Any, File]) -> T.Any:  #390 (line in Coconut source)
    """replaceExtension :: MonadThrow m => String -> Path b File -> m (Path b File) -- or adds one if there isn't any"""  #391 (line in Coconut source)
    return _coconut_tail_call_of(addExtension)(extension, either(const(path), _coconut.operator.itemgetter((0)), _split_extension(path)))  #392 (line in Coconut source)


# Either kind:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceExtension)  #390 (line in Coconut source)


_coconut_typevar_T__5 = _coconut.typing.TypeVar("_coconut_typevar_T__5", infer_variance=True)  #398 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_SomeBase: 'SomeBase[_coconut.typing.Any]'  #398 (line in Coconut source)
class _coconut_union_SomeBase(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_T__5]):  #398 (line in Coconut source)
    """data SomeBase t = Abs (Path Abs t) | Rel (Path Rel t) -- SomeAbs and SomeRel here"""  #399 (line in Coconut source)
    __slots__ = ()  #398 (line in Coconut source)
    if TYPE_CHECKING:  #398 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SomeBase[_coconut.typing.Any]], ...]]'  #398 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SomeBase[_coconut.typing.Any]]]'  #398 (line in Coconut source)
    else:  #398 (line in Coconut source)
        _coconut_union_variants = ('SomeAbs', 'SomeRel')  #398 (line in Coconut source)

    def __fspath__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #403 (line in Coconut source)
        return str(self.path)  #403 (line in Coconut source)


    def __str__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #405 (line in Coconut source)
        return str(self.path)  #405 (line in Coconut source)


    @_coconut_tco  #407 (line in Coconut source)
    def __show__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #407 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.path)  #407 (line in Coconut source)


    def __toJSONKey__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #409 (line in Coconut source)
        return str(self)  #409 (line in Coconut source)


    @_coconut_tco  #411 (line in Coconut source)
    def __toJSON__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #411 (line in Coconut source)
        return _coconut_tail_call_of(self.path.__toJSON__)()  #411 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #398 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SomeBase = _coconut.class_named(_coconut_py_str('SomeBase'))(_coconut_union_SomeBase)  #398 (line in Coconut source)
if TYPE_CHECKING:  #400 (line in Coconut source)
    class _coconut_data_fields_SomeAbs(_coconut.typing.Tuple['Path[Abs, _coconut_typevar_T__5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_T__5]):  #400 (line in Coconut source)
        __match_args__ = ('path',)  #400 (line in Coconut source)
        def __new__(cls, path: 'Path[Abs, _coconut_typevar_T__5]'):  #400 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #400 (line in Coconut source)
        @_coconut.property  #400 (line in Coconut source)
        def path(self) -> 'Path[Abs, _coconut_typevar_T__5]':  #400 (line in Coconut source)
            raise _coconut.NotImplementedError()  #400 (line in Coconut source)
else:  #400 (line in Coconut source)
    class _coconut_data_fields_SomeAbs(_coconut.NamedTuple("SomeAbs", [("path", 'Path[Abs, _coconut_typevar_T__5]')]), _coconut.typing.Generic[_coconut_typevar_T__5]):  #400 (line in Coconut source)
        __slots__ = ()  #400 (line in Coconut source)
class SomeAbs(_coconut_union_SomeBase[_coconut_typevar_T__5], _coconut_data_fields_SomeAbs[_coconut_typevar_T__5], _coconut.union_variant):  #400 (line in Coconut source)
    __slots__ = ()  #400 (line in Coconut source)
    _coconut_is_data = True  #400 (line in Coconut source)
    __match_args__ = ('path',)  #400 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #400 (line in Coconut source)
    def __eq__(self, other):  #400 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #400 (line in Coconut source)
    def __hash__(self):  #400 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #400 (line in Coconut source)
    if not TYPE_CHECKING:  #400 (line in Coconut source)
        path: Path[Abs, _coconut_typevar_T__5]  #400 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #400 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #400 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #400 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #400 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #400 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #400 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #400 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #400 (line in Coconut source)
if TYPE_CHECKING:  #401 (line in Coconut source)
    class _coconut_data_fields_SomeRel(_coconut.typing.Tuple['Path[Rel, _coconut_typevar_T__5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_T__5]):  #401 (line in Coconut source)
        __match_args__ = ('path',)  #401 (line in Coconut source)
        def __new__(cls, path: 'Path[Rel, _coconut_typevar_T__5]'):  #401 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #401 (line in Coconut source)
        @_coconut.property  #401 (line in Coconut source)
        def path(self) -> 'Path[Rel, _coconut_typevar_T__5]':  #401 (line in Coconut source)
            raise _coconut.NotImplementedError()  #401 (line in Coconut source)
else:  #401 (line in Coconut source)
    class _coconut_data_fields_SomeRel(_coconut.NamedTuple("SomeRel", [("path", 'Path[Rel, _coconut_typevar_T__5]')]), _coconut.typing.Generic[_coconut_typevar_T__5]):  #401 (line in Coconut source)
        __slots__ = ()  #401 (line in Coconut source)
class SomeRel(_coconut_union_SomeBase[_coconut_typevar_T__5], _coconut_data_fields_SomeRel[_coconut_typevar_T__5], _coconut.union_variant):  #401 (line in Coconut source)
    __slots__ = ()  #401 (line in Coconut source)
    _coconut_is_data = True  #401 (line in Coconut source)
    __match_args__ = ('path',)  #401 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #401 (line in Coconut source)
    def __eq__(self, other):  #401 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #401 (line in Coconut source)
    def __hash__(self):  #401 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #401 (line in Coconut source)
    if not TYPE_CHECKING:  #401 (line in Coconut source)
        path: Path[Rel, _coconut_typevar_T__5]  #401 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #401 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #401 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #401 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #401 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #401 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #401 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #401 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #401 (line in Coconut source)
if TYPE_CHECKING:  #398 (line in Coconut source)
    SomeBase: _coconut.typing.TypeAlias = _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    _coconut_union_SomeBase.__union_variants__ = (SomeAbs, SomeRel)  #398 (line in Coconut source)
    _coconut_union_SomeBase.__union__ = _coconut_union_SomeBase  #398 (line in Coconut source)
    SomeBase = _coconut_union_SomeBase  #398 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #415 (line in Coconut source)
def prjSomeBase(func: _coconut.typing.Callable[[Path[T.Any, T.Any]], _coconut_typevar_A_1], path: SomeBase[T.Any]) -> _coconut_typevar_A_1:  #414 (line in Coconut source)
    """prjSomeBase :: (forall b. Path b t -> a) -> SomeBase t -> a"""  #415 (line in Coconut source)
    return _coconut_tail_call_of(func)(path.path)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prjSomeBase)  #414 (line in Coconut source)


def mapSomeBase(  #419 (line in Coconut source)
    func: _coconut.typing.Callable[[Path[T.Any, T.Any]], Path[T.Any, T.Any]],  #420 (line in Coconut source)
    path: SomeBase[T.Any]  #421 (line in Coconut source)
    ) -> SomeBase[T.Any]:  #422 (line in Coconut source)
    """mapSomeBase :: (forall b. Path b t -> Path b t') -> SomeBase t -> SomeBase t'"""  #423 (line in Coconut source)
    _coconut_case_match_to_1 = path  #424 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #425 (line in Coconut source)
    if TYPE_CHECKING:  #425 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #425 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #425 (line in Coconut source)
        p = _coconut_sentinel  #425 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, SomeAbs):  #425 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is SomeAbs and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, SomeAbs, 'SomeAbs', 1)  #425 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #425 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_0[0]  #425 (line in Coconut source)
            _coconut_case_match_check_1 = True  #425 (line in Coconut source)
    if _coconut_case_match_check_1:  #425 (line in Coconut source)
        p = _coconut_match_set_name_p  #425 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #425 (line in Coconut source)
        return SomeAbs(func(p))  #425 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #426 (line in Coconut source)
        if TYPE_CHECKING:  #426 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #426 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #426 (line in Coconut source)
            p = _coconut_sentinel  #426 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, SomeRel):  #426 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is SomeRel and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, SomeRel, 'SomeRel', 1)  #426 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #426 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_1[0]  #426 (line in Coconut source)
                _coconut_case_match_check_1 = True  #426 (line in Coconut source)
        if _coconut_case_match_check_1:  #426 (line in Coconut source)
            p = _coconut_match_set_name_p  #426 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #426 (line in Coconut source)
            return SomeRel(func(p))  #426 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #424 (line in Coconut source)
        if TYPE_CHECKING:  #424 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #424 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, SomeAbs) or _coconut.isinstance(_coconut_case_match_to_1, SomeRel):  #424 (line in Coconut source)
                _coconut.match_already_handled()  #424 (line in Coconut source)
            else:  #424 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #424 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #424 (line in Coconut source)

    raise _coconut_MatchError('match path:', _coconut_case_match_to_1)  #424 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSomeBase)  #419 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def _either_base(  #429 (line in Coconut source)
    absolute: _Result[T.Any],  #430 (line in Coconut source)
    relative: _Result[T.Any],  #431 (line in Coconut source)
    problem: PathException  #432 (line in Coconut source)
    ) -> T.Any:  #433 (line in Coconut source)
    _coconut_case_match_to_2 = (absolute, relative)  #434 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #435 (line in Coconut source)
    if TYPE_CHECKING:  #435 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #435 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #435 (line in Coconut source)
        _coconut_match_set_name_path = _coconut_sentinel  #435 (line in Coconut source)
        path = _coconut_sentinel  #435 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #435 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_case_match_to_2[0]  #435 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_2, Right):  #435 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #435 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_3[0]  #435 (line in Coconut source)
                _coconut_case_match_check_2 = True  #435 (line in Coconut source)
    if _coconut_case_match_check_2:  #435 (line in Coconut source)
        path = _coconut_match_set_name_path  #435 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #435 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(path), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #435 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #435 (line in Coconut source)
        return _coconut_tail_call_of(pure)(SomeAbs(path))  #435 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #436 (line in Coconut source)
        if TYPE_CHECKING:  #436 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #436 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_2[0], _coconut.unhandled_data_type(Right, 1)[0] or Right)  #436 (line in Coconut source)
            _coconut_case_match_to_2 = (_coconut_case_match_to_2[0], _coconut_case_match_to_2[1])  #436 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #436 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_sentinel  #436 (line in Coconut source)
            path = _coconut_sentinel  #436 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #436 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_2[1]  #436 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_4, Right):  #436 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #436 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #436 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_5[0]  #436 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #436 (line in Coconut source)
        if _coconut_case_match_check_2:  #436 (line in Coconut source)
            path = _coconut_match_set_name_path  #436 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #436 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Right(path))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #436 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #436 (line in Coconut source)
            return _coconut_tail_call_of(pure)(SomeRel(path))  #436 (line in Coconut source)
    return _coconut_tail_call_of(throwM)(problem)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_base)  #429 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def parseSomeDir(path: str) -> T.Any:  #440 (line in Coconut source)
    """parseSomeDir :: MonadThrow m => FilePath -> m (SomeBase Dir)"""  #441 (line in Coconut source)
    return _coconut_tail_call_of(_either_base)(_abs_dir(path), _rel_dir(path), InvalidDir(path))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSomeDir)  #440 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def parseSomeFile(path: str) -> T.Any:  #445 (line in Coconut source)
    """parseSomeFile :: MonadThrow m => FilePath -> m (SomeBase File)"""  #446 (line in Coconut source)
    return _coconut_tail_call_of(_either_base)(_abs_file(path), _rel_file(path), InvalidFile(path))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSomeFile)  #445 (line in Coconut source)


def fromSomeDir(path: SomeBase[Dir]) -> str:  #450 (line in Coconut source)
    """fromSomeDir :: SomeBase Dir -> FilePath"""  #451 (line in Coconut source)
    return str(path)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSomeDir)  #450 (line in Coconut source)


def fromSomeFile(path: SomeBase[File]) -> str:  #455 (line in Coconut source)
    """fromSomeFile :: SomeBase File -> FilePath"""  #456 (line in Coconut source)
    return str(path)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSomeFile)  #455 (line in Coconut source)


__all__ = [  #460 (line in Coconut source)
    "Path",  #461 (line in Coconut source)
    "Abs",  #462 (line in Coconut source)
    "Rel",  #463 (line in Coconut source)
    "File",  #464 (line in Coconut source)
    "Dir",  #465 (line in Coconut source)
    "PathException",  #466 (line in Coconut source)
    "InvalidAbsDir",  #467 (line in Coconut source)
    "InvalidRelDir",  #468 (line in Coconut source)
    "InvalidAbsFile",  #469 (line in Coconut source)
    "InvalidRelFile",  #470 (line in Coconut source)
    "InvalidFile",  #471 (line in Coconut source)
    "InvalidDir",  #472 (line in Coconut source)
    "NotAProperPrefix",  #473 (line in Coconut source)
    "HasNoExtension",  #474 (line in Coconut source)
    "InvalidExtension",  #475 (line in Coconut source)
    "parseAbsDir",  #476 (line in Coconut source)
    "parseRelDir",  #477 (line in Coconut source)
    "parseAbsFile",  #478 (line in Coconut source)
    "parseRelFile",  #479 (line in Coconut source)
    "absdir",  #480 (line in Coconut source)
    "reldir",  #481 (line in Coconut source)
    "absfile",  #482 (line in Coconut source)
    "relfile",  #483 (line in Coconut source)
    "mkAbsDir",  #484 (line in Coconut source)
    "mkRelDir",  #485 (line in Coconut source)
    "mkAbsFile",  #486 (line in Coconut source)
    "mkRelFile",  #487 (line in Coconut source)
    "toFilePath",  #488 (line in Coconut source)
    "fromAbsDir",  #489 (line in Coconut source)
    "fromRelDir",  #490 (line in Coconut source)
    "fromAbsFile",  #491 (line in Coconut source)
    "fromRelFile",  #492 (line in Coconut source)
    "stripProperPrefix",  #493 (line in Coconut source)
    "isProperPrefixOf",  #494 (line in Coconut source)
    "replaceProperPrefix",  #495 (line in Coconut source)
    "parent",  #496 (line in Coconut source)
    "splitDrive",  #497 (line in Coconut source)
    "takeDrive",  #498 (line in Coconut source)
    "dropDrive",  #499 (line in Coconut source)
    "isDrive",  #500 (line in Coconut source)
    "filename",  #501 (line in Coconut source)
    "dirname",  #502 (line in Coconut source)
    "splitExtension",  #503 (line in Coconut source)
    "fileExtension",  #504 (line in Coconut source)
    "addExtension",  #505 (line in Coconut source)
    "replaceExtension",  #506 (line in Coconut source)
    "SomeBase",  #507 (line in Coconut source)
    "prjSomeBase",  #508 (line in Coconut source)
    "mapSomeBase",  #509 (line in Coconut source)
    "parseSomeDir",  #510 (line in Coconut source)
    "parseSomeFile",  #511 (line in Coconut source)
    "fromSomeDir",  #512 (line in Coconut source)
    "fromSomeFile",  #513 (line in Coconut source)
    "SomeAbs",  #514 (line in Coconut source)
    "SomeRel", "_coconut_op_U3c_U2f_U3e"]  #515 (line in Coconut source)
