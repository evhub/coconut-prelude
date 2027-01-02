#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x45d2af10

# Compiled with Coconut version 3.4.0-post_dev144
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



import os as _os  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Control.Exception import throw  #20 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #21 (line in Coconut source)
import prelude.System.FilePath as F  #22 (line in Coconut source)


class Abs():  #25 (line in Coconut source)
    """data Abs -- an absolute path"""  #26 (line in Coconut source)


class Rel():  #29 (line in Coconut source)
    """data Rel -- a relative path"""  #30 (line in Coconut source)


class File():  #33 (line in Coconut source)
    """data File -- a file's path"""  #34 (line in Coconut source)


class Dir():  #37 (line in Coconut source)
    """data Dir -- a directory's path"""  #38 (line in Coconut source)


class PathException(Exception):  #41 (line in Coconut source)
    """
    data PathException = InvalidAbsDir FilePath | InvalidRelDir FilePath | InvalidAbsFile FilePath
        | InvalidRelFile FilePath | InvalidFile FilePath | InvalidDir FilePath | NotAProperPrefix FilePath FilePath
        | HasNoExtension FilePath | InvalidExtension String
    """  #46 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #48 (line in Coconut source)
        return (type(self) is type(other) and self.args == other.args)  #49 (line in Coconut source)


    def __hash__(self) -> int:  #52 (line in Coconut source)
        return hash((type(self), self.args))  #52 (line in Coconut source)


    def __str__(self) -> str:  #54 (line in Coconut source)
        return " ".join([type(self).__name__, *map(show, self.args)])  #54 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #54 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #54 (line in Coconut source)

class InvalidAbsDir(PathException): pass  #57 (line in Coconut source)
class InvalidRelDir(PathException): pass  #58 (line in Coconut source)
class InvalidAbsFile(PathException): pass  #59 (line in Coconut source)
class InvalidRelFile(PathException): pass  #60 (line in Coconut source)
class InvalidFile(PathException): pass  #61 (line in Coconut source)
class InvalidDir(PathException): pass  #62 (line in Coconut source)
class NotAProperPrefix(PathException): pass  #63 (line in Coconut source)
class HasNoExtension(PathException): pass  #64 (line in Coconut source)


class InvalidExtension(PathException):  #67 (line in Coconut source)
    def __str__(self) -> str:  #68 (line in Coconut source)
        return (f"Invalid extension [{self.args[0]}]. A valid extension starts with a '.' followed by one or more "  #69 (line in Coconut source)
            + "characters other than '.', and it must be a valid filename, notably it cannot include a path separator.")  #70 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #68 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #68 (line in Coconut source)

_REL_ROOT = "." + F.pathSeparator  #74 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #76 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    _Result = _coconut.TypeAliasType("_Result", 'Either[PathException, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    _Result = _coconut_type_alias('_Result', 'Either[PathException, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #76 (line in Coconut source)



_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_T__0 = _coconut.typing.TypeVar("_coconut_typevar_T__0", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_Path(_coconut.data_own.lt, _coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_T__0]):  #80 (line in Coconut source)
        __match_args__ = ('path',)  #80 (line in Coconut source)
        def __new__(cls, path: 'str') -> 'Path[_coconut.typing.Any, _coconut.typing.Any]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def path(self) -> 'str':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_Path(_coconut.NamedTuple("Path", [("path", 'str')]), _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_T__0]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
@derive_data_methods  #79 (line in Coconut source)
class Path(_coconut_data_fields_Path[_coconut_typevar_B_0, _coconut_typevar_T__0], _coconut.typing.Generic[_coconut_typevar_B_0, _coconut_typevar_T__0]):  #80 (line in Coconut source)
    """
    newtype Path b t = Path FilePath -- b is Abs or Rel, and t is File or Dir
    instance ToJSON (Path b t); instance FromJSON (Path b t); …
    """  #84 (line in Coconut source)

    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('path',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        path: str  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    def __fspath__(self) -> str:  #86 (line in Coconut source)
        return self.path or _REL_ROOT  #86 (line in Coconut source)


    def __str__(self) -> str:  #88 (line in Coconut source)
        return self.path or _REL_ROOT  #88 (line in Coconut source)


    def __repr__(self) -> str:  #90 (line in Coconut source)
        return f"<Path {str(self)!r}>"  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __show__(self) -> str:  #92 (line in Coconut source)
        return _coconut_tail_call_of(show)(str(self))  #92 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #94 (line in Coconut source)
        return (self.path < other.path if (isinstance)(other, Path) else NotImplemented)  #95 (line in Coconut source)


    def __toJSONKey__(self) -> str:  #98 (line in Coconut source)
        return str(self)  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #100 (line in Coconut source)
        from prelude.Data.Aeson import String  #101 (line in Coconut source)

        return _coconut_tail_call_of(String)(str(self))  #103 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def __parseJSON__(value: T.Any, base: T.Any=T.Any, kind: T.Any=T.Any) -> T.Any:  #106 (line in Coconut source)
        """A Path[Abs, File], and so on."""  #107 (line in Coconut source)
        from prelude.Data.Aeson import withText  #108 (line in Coconut source)

        return _coconut_tail_call_of(withText)("Path", _coconut_partial(_fromJSON, base, kind), value)  #110 (line in Coconut source)


    @staticmethod  #112 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def __fromJSONKey__(  #113 (line in Coconut source)
        key: str,  #114 (line in Coconut source)
        base: T.Any=T.Any,  #115 (line in Coconut source)
        kind: T.Any=T.Any  #116 (line in Coconut source)
        ) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_fromJSON)(base, kind, key)  #117 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #113 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def _fromJSON(base: T.Any, kind: T.Any, text: str) -> T.Any:  #120 (line in Coconut source)
    parsers = {  #121 (line in Coconut source)
        (Abs, Dir): _abs_dir,  #122 (line in Coconut source)
        (Rel, Dir): _rel_dir,  #123 (line in Coconut source)
        (Abs, File): _abs_file,  #124 (line in Coconut source)
        (Rel, File): _rel_file}  #125 (line in Coconut source)
    if (base, kind) not in parsers:  #127 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #128 (line in Coconut source)
            "Path: the type has to say what kind of path it is, such as Path[Abs, File]")  #129 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda err: Left(str(err)), Right, parsers[base, kind](text))  #131 (line in Coconut source)


# Making them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fromJSON)  #120 (line in Coconut source)


def _has_parent(path: str) -> bool:  #137 (line in Coconut source)
    return ".." in F.splitDirectories(path)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_parent)  #137 (line in Coconut source)


def _single_lead(path: str) -> str:  #140 (line in Coconut source)
    return (F.pathSeparator + path.lstrip(F.pathSeparator)  #141 (line in Coconut source)
        if path.startswith(F.pathSeparator)  #142 (line in Coconut source)
        else path)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single_lead)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _file(path: str) -> str:  #147 (line in Coconut source)
    # (on Windows, two separators begin the name of a server)
    if _os.name == "nt":  #149 (line in Coconut source)
        return _coconut_tail_call_of(F.normalise)(path)  #149 (line in Coconut source)
    return _coconut_tail_call_of(_single_lead)(F.normalise(path))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file)  #147 (line in Coconut source)


def _directory(path: str) -> str:  #152 (line in Coconut source)
    _coconut_where_ended_0 = F.addTrailingPathSeparator(_file(path))  #154 (line in Coconut source)


    return "" if _coconut_where_ended_0 == _REL_ROOT else _coconut_where_ended_0  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directory)  #152 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _abs_dir(path: str) -> _Result[Path[Abs, Dir]]:  #157 (line in Coconut source)
    if (F.isAbsolute(path) and not _has_parent(path) and F.isValid(path)):  #159 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_directory(path)))  #158 (line in Coconut source)
    return _coconut_tail_call_of(Left)(InvalidAbsDir(path))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abs_dir)  #157 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _rel_dir(path: str) -> _Result[Path[Rel, Dir]]:  #163 (line in Coconut source)
    if (path and not F.isAbsolute(path) and not _has_parent(path) and F.isValid(path)):  #165 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_directory(path)))  #164 (line in Coconut source)
    return _coconut_tail_call_of(Left)(InvalidRelDir(path))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rel_dir)  #163 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _is_file(path: str) -> bool:  #169 (line in Coconut source)
    if not (path not in ("", ".")):  #170 (line in Coconut source)
        return False  #170 (line in Coconut source)
    if F.hasTrailingPathSeparator(path):  #171 (line in Coconut source)
        return False  #171 (line in Coconut source)
    if _has_parent(path):  #172 (line in Coconut source)
        return False  #172 (line in Coconut source)
    return _coconut_tail_call_of(F.isValid)(path)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_file)  #169 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _abs_file(path: str) -> _Result[Path[Abs, File]]:  #177 (line in Coconut source)
    if F.isAbsolute(path) and _is_file(path) and _is_file(_file(path)):  #178 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_file(path)))  #178 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #178 (line in Coconut source)
        InvalidAbsFile(path))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abs_file)  #177 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _rel_file(path: str) -> _Result[Path[Rel, File]]:  #183 (line in Coconut source)
    if not F.isAbsolute(path) and _is_file(path) and _is_file(_file(path)):  #184 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(_file(path)))  #184 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #184 (line in Coconut source)
        InvalidRelFile(path))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rel_file)  #183 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _throwing(result: _Result[T.Any]) -> T.Any:  #189 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, result)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing)  #189 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def parseAbsDir(path: str) -> T.Any:  #192 (line in Coconut source)
    """parseAbsDir :: MonadThrow m => FilePath -> m (Path Abs Dir)"""  #193 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_abs_dir(path))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAbsDir)  #192 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def parseRelDir(path: str) -> T.Any:  #197 (line in Coconut source)
    """parseRelDir :: MonadThrow m => FilePath -> m (Path Rel Dir)"""  #198 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_rel_dir(path))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRelDir)  #197 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def parseAbsFile(path: str) -> T.Any:  #202 (line in Coconut source)
    """parseAbsFile :: MonadThrow m => FilePath -> m (Path Abs File)"""  #203 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_abs_file(path))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAbsFile)  #202 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def parseRelFile(path: str) -> T.Any:  #207 (line in Coconut source)
    """parseRelFile :: MonadThrow m => FilePath -> m (Path Rel File)"""  #208 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_rel_file(path))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRelFile)  #207 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def absdir(path: str) -> Path[Abs, Dir]:  #212 (line in Coconut source)
    """[absdir|/home/ann|] :: Path Abs Dir -- a path that's known to be right, or else a PathException"""  #213 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _abs_dir(path))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absdir)  #212 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def reldir(path: str) -> Path[Rel, Dir]:  #217 (line in Coconut source)
    """[reldir|src/lib|] :: Path Rel Dir"""  #218 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _rel_dir(path))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reldir)  #217 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def absfile(path: str) -> Path[Abs, File]:  #222 (line in Coconut source)
    """[absfile|/etc/hosts|] :: Path Abs File"""  #223 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _abs_file(path))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absfile)  #222 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def relfile(path: str) -> Path[Rel, File]:  #227 (line in Coconut source)
    """[relfile|notes.md|] :: Path Rel File"""  #228 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _rel_file(path))  #229 (line in Coconut source)


#: mkAbsDir, mkRelDir, mkAbsFile, mkRelFile :: FilePath -> Q Exp
if not TYPE_CHECKING: _coconut_lazy_annotate_def(relfile)  #227 (line in Coconut source)


mkAbsDir = absdir  #233 (line in Coconut source)
mkRelDir = reldir  #234 (line in Coconut source)
mkAbsFile = absfile  #235 (line in Coconut source)
mkRelFile = relfile  #236 (line in Coconut source)


# Using them:




_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #245 (line in Coconut source)
_coconut_typevar_T__1 = _coconut.typing.TypeVar("_coconut_typevar_T__1", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def _coconut_op_U3c_U2f_U3e(directory: Path[_coconut_typevar_B_1, Dir], path: Path[Rel, _coconut_typevar_T__1]) -> Path[_coconut_typevar_B_1, _coconut_typevar_T__1]:  #245 (line in Coconut source)
    """(</>) :: Path b Dir -> Path Rel t -> Path b t"""  #246 (line in Coconut source)
    return _coconut_tail_call_of(Path)(directory.path + path.path)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U3e)  #245 (line in Coconut source)


def toFilePath(path: Path[T.Any, T.Any]) -> str:  #250 (line in Coconut source)
    """toFilePath :: Path b t -> FilePath"""  #251 (line in Coconut source)
    return str(path)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFilePath)  #250 (line in Coconut source)


def fromAbsDir(path: Path[Abs, Dir]) -> str:  #255 (line in Coconut source)
    """fromAbsDir :: Path Abs Dir -> FilePath"""  #256 (line in Coconut source)
    return str(path)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAbsDir)  #255 (line in Coconut source)


def fromRelDir(path: Path[Rel, Dir]) -> str:  #260 (line in Coconut source)
    """fromRelDir :: Path Rel Dir -> FilePath"""  #261 (line in Coconut source)
    return str(path)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRelDir)  #260 (line in Coconut source)


def fromAbsFile(path: Path[Abs, File]) -> str:  #265 (line in Coconut source)
    """fromAbsFile :: Path Abs File -> FilePath"""  #266 (line in Coconut source)
    return str(path)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAbsFile)  #265 (line in Coconut source)


def fromRelFile(path: Path[Rel, File]) -> str:  #270 (line in Coconut source)
    """fromRelFile :: Path Rel File -> FilePath"""  #271 (line in Coconut source)
    return str(path)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRelFile)  #270 (line in Coconut source)


_coconut_typevar_T__2 = _coconut.typing.TypeVar("_coconut_typevar_T__2", infer_variance=True)  #275 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def _strip_prefix(  #275 (line in Coconut source)
    directory: Path[T.Any, Dir],  #276 (line in Coconut source)
    path: Path[T.Any, _coconut_typevar_T__2]  #277 (line in Coconut source)
    ) -> _Result[Path[Rel, _coconut_typevar_T__2]]:  #278 (line in Coconut source)
    if (path.path.startswith(directory.path) and path.path != directory.path):  #280 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(path.path[len(directory.path):]))  #279 (line in Coconut source)
    return _coconut_tail_call_of(Left)(NotAProperPrefix(directory.path, path.path))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_strip_prefix)  #275 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def stripProperPrefix(directory: Path[T.Any, Dir], path: Path[T.Any, T.Any]) -> T.Any:  #284 (line in Coconut source)
    """stripProperPrefix :: MonadThrow m => Path b Dir -> Path b t -> m (Path Rel t) -- the path from a directory"""  #285 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_strip_prefix(directory, path))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripProperPrefix)  #284 (line in Coconut source)


def isProperPrefixOf(directory: Path[T.Any, Dir], path: Path[T.Any, T.Any]) -> bool:  #289 (line in Coconut source)
    """isProperPrefixOf :: Path b Dir -> Path b t -> Bool"""  #290 (line in Coconut source)
    return (isinstance)(_strip_prefix(directory, path), Right)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperPrefixOf)  #289 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def replaceProperPrefix(  #294 (line in Coconut source)
    source: Path[T.Any, Dir],  #295 (line in Coconut source)
    target: Path[T.Any, Dir],  #296 (line in Coconut source)
    path: Path[T.Any, T.Any]  #297 (line in Coconut source)
    ) -> T.Any:  #298 (line in Coconut source)
    """replaceProperPrefix :: MonadThrow m => Path b Dir -> Path b' Dir -> Path b t -> m (Path b' t)"""  #299 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_strip_prefix(source, path).__fmap__(lambda rest: (_coconut_op_U3c_U2f_U3e)(target, rest)))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceProperPrefix)  #294 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def parent(path: Path[_coconut_typevar_B_2, T.Any]) -> Path[_coconut_typevar_B_2, Dir]:  #303 (line in Coconut source)
    """parent :: Path b t -> Path b Dir -- of the root, itself"""  #304 (line in Coconut source)
    _coconut_case_match_to_0 = path.path  #305 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #306 (line in Coconut source)
    if TYPE_CHECKING:  #306 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #306 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #306 (line in Coconut source)
        p = _coconut.unmatched  #306 (line in Coconut source)
    _coconut_match_set_name_p = _coconut_case_match_to_0  #306 (line in Coconut source)
    _coconut_case_match_check_0 = True  #306 (line in Coconut source)
    if _coconut_case_match_check_0:  #306 (line in Coconut source)
        p = _coconut_match_set_name_p  #306 (line in Coconut source)
    if _coconut_case_match_check_0 and not (not p or F.isDrive(p)):  #306 (line in Coconut source)
        _coconut_case_match_check_0 = False  #306 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #306 (line in Coconut source)
        if TYPE_CHECKING:  #306 (line in Coconut source)
            assert not p or F.isDrive(p)  #306 (line in Coconut source)
        return _coconut_tail_call_of(Path)(p)  #306 (line in Coconut source)
    if TYPE_CHECKING:  #307 (line in Coconut source)
        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #307 (line in Coconut source)
    p = _coconut_case_match_to_0  #307 (line in Coconut source)
    return _coconut_tail_call_of(Path)(_directory(F.takeDirectory(F.dropTrailingPathSeparator(p))))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parent)  #303 (line in Coconut source)


_coconut_typevar_T__3 = _coconut.typing.TypeVar("_coconut_typevar_T__3", infer_variance=True)  #310 (line in Coconut source)

def splitDrive(path: Path[Abs, _coconut_typevar_T__3]) -> (_coconut.typing.Tuple[Path[Abs, Dir], Maybe[Path[Rel, _coconut_typevar_T__3]]]):  #310 (line in Coconut source)
    """splitDrive :: Path Abs t -> (Path Abs Dir, Maybe (Path Rel t))"""  #311 (line in Coconut source)
    _coconut_where_drive_0, _coconut_where_rest_0 = F.splitDrive(path.path)  #313 (line in Coconut source)


    return (Path(_coconut_where_drive_0), Just(Path(_coconut_where_rest_0)) if _coconut_where_rest_0 else nothing)  #312 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitDrive)  #310 (line in Coconut source)


def takeDrive(path: Path[Abs, T.Any]) -> Path[Abs, Dir]:  #316 (line in Coconut source)
    """takeDrive :: Path Abs t -> Path Abs Dir"""  #317 (line in Coconut source)
    return splitDrive(path)[0]  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDrive)  #316 (line in Coconut source)


_coconut_typevar_T__4 = _coconut.typing.TypeVar("_coconut_typevar_T__4", infer_variance=True)  #321 (line in Coconut source)

def dropDrive(path: Path[Abs, _coconut_typevar_T__4]) -> Maybe[Path[Rel, _coconut_typevar_T__4]]:  #321 (line in Coconut source)
    """dropDrive :: Path Abs t -> Maybe (Path Rel t)"""  #322 (line in Coconut source)
    return splitDrive(path)[1]  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropDrive)  #321 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def isDrive(path: Path[Abs, Dir]) -> bool:  #326 (line in Coconut source)
    """isDrive :: Path Abs Dir -> Bool"""  #327 (line in Coconut source)
    return _coconut_tail_call_of(F.isDrive)(path.path)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDrive)  #326 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def filename(path: Path[T.Any, File]) -> Path[Rel, File]:  #331 (line in Coconut source)
    """filename :: Path b File -> Path Rel File"""  #332 (line in Coconut source)
    return _coconut_tail_call_of(Path)(F.takeFileName(path.path))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filename)  #331 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def dirname(path: Path[T.Any, Dir]) -> Path[Rel, Dir]:  #336 (line in Coconut source)
    """dirname :: Path b Dir -> Path Rel Dir -- its last part"""  #337 (line in Coconut source)
    return _coconut_tail_call_of(Path)("" if not path.path or F.isDrive(path.path) else F.splitPath(path.path)[-1])  #338 (line in Coconut source)


# Extensions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dirname)  #336 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #344 (line in Coconut source)

@_coconut_tco  # (dots at the end of a name belong to its extension, and ones at the start don't count)  #345 (line in Coconut source)
def _split_extension(path: Path[_coconut_typevar_B_3, File]) -> _Result[(_coconut.typing.Tuple[Path[_coconut_typevar_B_3, File], str])]:  #344 (line in Coconut source)

    directory, name = F.splitFileName(path.path)  #346 (line in Coconut source)
    core = name.rstrip(".")  #347 (line in Coconut source)
    stem, dot, extension = core.rpartition(".")  #348 (line in Coconut source)
    if not dot or not extension or stem in ("", ".", ".."):  #349 (line in Coconut source)
        return _coconut_tail_call_of(Left)(HasNoExtension(path.path))  #350 (line in Coconut source)
    return _coconut_tail_call_of(Right)((  #351 (line in Coconut source)
            Path((directory if directory != _REL_ROOT else "") + stem),  #353 (line in Coconut source)
            "." + extension + name[len(core):]))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_extension)  #344 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def splitExtension(path: Path[T.Any, File]) -> T.Any:  #359 (line in Coconut source)
    """
    splitExtension :: MonadThrow m => Path b File -> m (Path b File, String)
    -- the last extension, with its dot; it's always addExtension's inverse
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_split_extension(path))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtension)  #359 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def fileExtension(path: Path[T.Any, File]) -> T.Any:  #367 (line in Coconut source)
    """fileExtension :: MonadThrow m => Path b File -> m String"""  #368 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_split_extension(path).__fmap__(_coconut.operator.itemgetter((1))))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileExtension)  #367 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #372 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def _with_extension(extension: str, path: Path[_coconut_typevar_B_4, File]) -> _Result[Path[_coconut_typevar_B_4, File]]:  #372 (line in Coconut source)
    core = extension[1:].rstrip(".")  #373 (line in Coconut source)
    valid = (  #374 (line in Coconut source)
        extension.startswith(".")  #375 (line in Coconut source)
        and core  #376 (line in Coconut source)
        and "." not in core  #377 (line in Coconut source)
        and not any(map(F.isPathSeparator, extension))  #378 (line in Coconut source)
        and (isinstance)(_rel_file(extension), Right))  #379 (line in Coconut source)
    if valid:  #383 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Path(path.path + extension))  #382 (line in Coconut source)
    return _coconut_tail_call_of(Left)(InvalidExtension(extension))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_extension)  #372 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def addExtension(extension: str, path: Path[T.Any, File]) -> T.Any:  #388 (line in Coconut source)
    """addExtension :: MonadThrow m => String -> Path b File -> m (Path b File) -- addExtension(".gz", path)"""  #389 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(_with_extension(extension, path))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExtension)  #388 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def replaceExtension(extension: str, path: Path[T.Any, File]) -> T.Any:  #393 (line in Coconut source)
    """replaceExtension :: MonadThrow m => String -> Path b File -> m (Path b File) -- or adds one if there isn't any"""  #394 (line in Coconut source)
    return _coconut_tail_call_of(addExtension)(extension, either(const(path), _coconut.operator.itemgetter((0)), _split_extension(path)))  #395 (line in Coconut source)


# Either kind:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceExtension)  #393 (line in Coconut source)


_coconut_typevar_T__5 = _coconut.typing.TypeVar("_coconut_typevar_T__5", infer_variance=True)  #401 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_SomeBase: 'SomeBase[_coconut.typing.Any]'  #401 (line in Coconut source)
class _coconut_union_SomeBase(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_T__5]):  #401 (line in Coconut source)
    """data SomeBase t = Abs (Path Abs t) | Rel (Path Rel t) -- SomeAbs and SomeRel here"""  #402 (line in Coconut source)
    __slots__ = ()  #401 (line in Coconut source)
    if TYPE_CHECKING:  #401 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SomeBase[_coconut.typing.Any]], ...]]'  #401 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SomeBase[_coconut.typing.Any]]]'  #401 (line in Coconut source)
    else:  #401 (line in Coconut source)
        _coconut_union_variants = ('SomeAbs', 'SomeRel')  #401 (line in Coconut source)

    def __fspath__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #406 (line in Coconut source)
        return str(self.path)  #406 (line in Coconut source)


    def __str__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #408 (line in Coconut source)
        return str(self.path)  #408 (line in Coconut source)


    @_coconut_tco  #410 (line in Coconut source)
    def __show__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #410 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.path)  #410 (line in Coconut source)


    def __toJSONKey__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #412 (line in Coconut source)
        return str(self)  #412 (line in Coconut source)


    @_coconut_tco  #414 (line in Coconut source)
    def __toJSON__(self: _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #414 (line in Coconut source)
        return _coconut_tail_call_of(self.path.__toJSON__)()  #414 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #401 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SomeBase = _coconut.class_named(_coconut_py_str('SomeBase'))(_coconut_union_SomeBase)  #401 (line in Coconut source)
if TYPE_CHECKING:  #403 (line in Coconut source)
    class _coconut_data_fields_SomeAbs(_coconut.typing.Tuple['Path[Abs, _coconut_typevar_T__5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_T__5]):  #403 (line in Coconut source)
        __match_args__ = ('path',)  #403 (line in Coconut source)
        def __new__(cls, path: 'Path[Abs, _coconut_typevar_T__5]'):  #403 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #403 (line in Coconut source)
        @_coconut.property  #403 (line in Coconut source)
        def path(self) -> 'Path[Abs, _coconut_typevar_T__5]':  #403 (line in Coconut source)
            raise _coconut.NotImplementedError()  #403 (line in Coconut source)
else:  #403 (line in Coconut source)
    class _coconut_data_fields_SomeAbs(_coconut.NamedTuple("SomeAbs", [("path", 'Path[Abs, _coconut_typevar_T__5]')]), _coconut.typing.Generic[_coconut_typevar_T__5]):  #403 (line in Coconut source)
        __slots__ = ()  #403 (line in Coconut source)
class SomeAbs(_coconut_union_SomeBase[_coconut_typevar_T__5], _coconut_data_fields_SomeAbs[_coconut_typevar_T__5], _coconut.union_variant):  #403 (line in Coconut source)
    __slots__ = ()  #403 (line in Coconut source)
    _coconut_is_data = True  #403 (line in Coconut source)
    __match_args__ = ('path',)  #403 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #403 (line in Coconut source)
    def __eq__(self, other):  #403 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #403 (line in Coconut source)
    def __hash__(self):  #403 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #403 (line in Coconut source)
    if not TYPE_CHECKING:  #403 (line in Coconut source)
        path: Path[Abs, _coconut_typevar_T__5]  #403 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #403 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #403 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #403 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #403 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #403 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #403 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #403 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #403 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #403 (line in Coconut source)
if TYPE_CHECKING:  #404 (line in Coconut source)
    class _coconut_data_fields_SomeRel(_coconut.typing.Tuple['Path[Rel, _coconut_typevar_T__5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_T__5]):  #404 (line in Coconut source)
        __match_args__ = ('path',)  #404 (line in Coconut source)
        def __new__(cls, path: 'Path[Rel, _coconut_typevar_T__5]'):  #404 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #404 (line in Coconut source)
        @_coconut.property  #404 (line in Coconut source)
        def path(self) -> 'Path[Rel, _coconut_typevar_T__5]':  #404 (line in Coconut source)
            raise _coconut.NotImplementedError()  #404 (line in Coconut source)
else:  #404 (line in Coconut source)
    class _coconut_data_fields_SomeRel(_coconut.NamedTuple("SomeRel", [("path", 'Path[Rel, _coconut_typevar_T__5]')]), _coconut.typing.Generic[_coconut_typevar_T__5]):  #404 (line in Coconut source)
        __slots__ = ()  #404 (line in Coconut source)
class SomeRel(_coconut_union_SomeBase[_coconut_typevar_T__5], _coconut_data_fields_SomeRel[_coconut_typevar_T__5], _coconut.union_variant):  #404 (line in Coconut source)
    __slots__ = ()  #404 (line in Coconut source)
    _coconut_is_data = True  #404 (line in Coconut source)
    __match_args__ = ('path',)  #404 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #404 (line in Coconut source)
    def __eq__(self, other):  #404 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #404 (line in Coconut source)
    def __hash__(self):  #404 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #404 (line in Coconut source)
    if not TYPE_CHECKING:  #404 (line in Coconut source)
        path: Path[Rel, _coconut_typevar_T__5]  #404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #404 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #404 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #404 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #404 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #404 (line in Coconut source)
if TYPE_CHECKING:  #401 (line in Coconut source)
    SomeBase: _coconut.typing.TypeAlias = _coconut.typing.Union[SomeAbs[_coconut_typevar_T__5], SomeRel[_coconut_typevar_T__5]]  #401 (line in Coconut source)
else:  #401 (line in Coconut source)
    _coconut_union_SomeBase.__union_variants__ = (SomeAbs, SomeRel)  #401 (line in Coconut source)
    _coconut_union_SomeBase.__union__ = _coconut_union_SomeBase  #401 (line in Coconut source)
    SomeBase = _coconut_union_SomeBase  #401 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def prjSomeBase(func: _coconut.typing.Callable[[Path[T.Any, T.Any]], _coconut_typevar_A_1], path: SomeBase[T.Any]) -> _coconut_typevar_A_1:  #417 (line in Coconut source)
    """prjSomeBase :: (forall b. Path b t -> a) -> SomeBase t -> a"""  #418 (line in Coconut source)
    return _coconut_tail_call_of(func)(path.path)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prjSomeBase)  #417 (line in Coconut source)


def mapSomeBase(  #422 (line in Coconut source)
    func: _coconut.typing.Callable[[Path[T.Any, T.Any]], Path[T.Any, T.Any]],  #423 (line in Coconut source)
    path: SomeBase[T.Any]  #424 (line in Coconut source)
    ) -> SomeBase[T.Any]:  #425 (line in Coconut source)
    """mapSomeBase :: (forall b. Path b t -> Path b t') -> SomeBase t -> SomeBase t'"""  #426 (line in Coconut source)
    _coconut_case_match_to_1 = path  #427 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #428 (line in Coconut source)
    if TYPE_CHECKING:  #428 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #428 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #428 (line in Coconut source)
        p = _coconut.unmatched  #428 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, SomeAbs):  #428 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is SomeAbs and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, SomeAbs, 'SomeAbs', 1)  #428 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #428 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_0[0]  #428 (line in Coconut source)
            _coconut_case_match_check_1 = True  #428 (line in Coconut source)
    if _coconut_case_match_check_1:  #428 (line in Coconut source)
        p = _coconut_match_set_name_p  #428 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #428 (line in Coconut source)
        return SomeAbs(func(p))  #428 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #429 (line in Coconut source)
        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #429 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #429 (line in Coconut source)
            p = _coconut.unmatched  #429 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, SomeRel):  #429 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is SomeRel and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, SomeRel, 'SomeRel', 1)  #429 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #429 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_1[0]  #429 (line in Coconut source)
                _coconut_case_match_check_1 = True  #429 (line in Coconut source)
        if _coconut_case_match_check_1:  #429 (line in Coconut source)
            p = _coconut_match_set_name_p  #429 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #429 (line in Coconut source)
            return SomeRel(func(p))  #429 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #427 (line in Coconut source)
        if TYPE_CHECKING:  #427 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #427 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, SomeAbs) or _coconut.isinstance(_coconut_case_match_to_1, SomeRel):  #427 (line in Coconut source)
                _coconut.match_already_handled()  #427 (line in Coconut source)
            else:  #427 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #427 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #427 (line in Coconut source)

    raise _coconut_MatchError('match path:', _coconut_case_match_to_1)  #427 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSomeBase)  #422 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def _either_base(  #432 (line in Coconut source)
    absolute: _Result[T.Any],  #433 (line in Coconut source)
    relative: _Result[T.Any],  #434 (line in Coconut source)
    problem: PathException  #435 (line in Coconut source)
    ) -> T.Any:  #436 (line in Coconut source)
    _coconut_case_match_to_2 = (absolute, relative)  #437 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #438 (line in Coconut source)
    if not TYPE_CHECKING:  #438 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #438 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #438 (line in Coconut source)
        if TYPE_CHECKING:  #438 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #438 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #438 (line in Coconut source)
            _coconut_match_set_name_path = _coconut.unmatched  #438 (line in Coconut source)
            path = _coconut.unmatched  #438 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #438 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_2[0]  #438 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #438 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #438 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_3[0]  #438 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #438 (line in Coconut source)
        if _coconut_case_match_check_2:  #438 (line in Coconut source)
            path = _coconut_match_set_name_path  #438 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #438 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(path), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #438 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #438 (line in Coconut source)
        return _coconut_tail_call_of(pure)(SomeAbs(path))  #438 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #439 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #439 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_2[0], _coconut.unhandled_data_type(Right, 1)[0] or Right)  #439 (line in Coconut source)
                _coconut_case_match_to_2 = (_coconut_case_match_to_2[0], _coconut_case_match_to_2[1])  #439 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #439 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #439 (line in Coconut source)
                path = _coconut.unmatched  #439 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #439 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_2[1]  #439 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #439 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #439 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_5[0]  #439 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #439 (line in Coconut source)
            if _coconut_case_match_check_2:  #439 (line in Coconut source)
                path = _coconut_match_set_name_path  #439 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #439 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Right(path))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #439 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #439 (line in Coconut source)
            return _coconut_tail_call_of(pure)(SomeRel(path))  #439 (line in Coconut source)
    return _coconut_tail_call_of(throwM)(problem)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_base)  #432 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def parseSomeDir(path: str) -> T.Any:  #443 (line in Coconut source)
    """parseSomeDir :: MonadThrow m => FilePath -> m (SomeBase Dir)"""  #444 (line in Coconut source)
    return _coconut_tail_call_of(_either_base)(_abs_dir(path), _rel_dir(path), InvalidDir(path))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSomeDir)  #443 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def parseSomeFile(path: str) -> T.Any:  #448 (line in Coconut source)
    """parseSomeFile :: MonadThrow m => FilePath -> m (SomeBase File)"""  #449 (line in Coconut source)
    return _coconut_tail_call_of(_either_base)(_abs_file(path), _rel_file(path), InvalidFile(path))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSomeFile)  #448 (line in Coconut source)


def fromSomeDir(path: SomeBase[Dir]) -> str:  #453 (line in Coconut source)
    """fromSomeDir :: SomeBase Dir -> FilePath"""  #454 (line in Coconut source)
    return str(path)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSomeDir)  #453 (line in Coconut source)


def fromSomeFile(path: SomeBase[File]) -> str:  #458 (line in Coconut source)
    """fromSomeFile :: SomeBase File -> FilePath"""  #459 (line in Coconut source)
    return str(path)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSomeFile)  #458 (line in Coconut source)


__all__ = [  #463 (line in Coconut source)
    "Path",  #464 (line in Coconut source)
    "Abs",  #465 (line in Coconut source)
    "Rel",  #466 (line in Coconut source)
    "File",  #467 (line in Coconut source)
    "Dir",  #468 (line in Coconut source)
    "PathException",  #469 (line in Coconut source)
    "InvalidAbsDir",  #470 (line in Coconut source)
    "InvalidRelDir",  #471 (line in Coconut source)
    "InvalidAbsFile",  #472 (line in Coconut source)
    "InvalidRelFile",  #473 (line in Coconut source)
    "InvalidFile",  #474 (line in Coconut source)
    "InvalidDir",  #475 (line in Coconut source)
    "NotAProperPrefix",  #476 (line in Coconut source)
    "HasNoExtension",  #477 (line in Coconut source)
    "InvalidExtension",  #478 (line in Coconut source)
    "parseAbsDir",  #479 (line in Coconut source)
    "parseRelDir",  #480 (line in Coconut source)
    "parseAbsFile",  #481 (line in Coconut source)
    "parseRelFile",  #482 (line in Coconut source)
    "absdir",  #483 (line in Coconut source)
    "reldir",  #484 (line in Coconut source)
    "absfile",  #485 (line in Coconut source)
    "relfile",  #486 (line in Coconut source)
    "mkAbsDir",  #487 (line in Coconut source)
    "mkRelDir",  #488 (line in Coconut source)
    "mkAbsFile",  #489 (line in Coconut source)
    "mkRelFile",  #490 (line in Coconut source)
    "toFilePath",  #491 (line in Coconut source)
    "fromAbsDir",  #492 (line in Coconut source)
    "fromRelDir",  #493 (line in Coconut source)
    "fromAbsFile",  #494 (line in Coconut source)
    "fromRelFile",  #495 (line in Coconut source)
    "stripProperPrefix",  #496 (line in Coconut source)
    "isProperPrefixOf",  #497 (line in Coconut source)
    "replaceProperPrefix",  #498 (line in Coconut source)
    "parent",  #499 (line in Coconut source)
    "splitDrive",  #500 (line in Coconut source)
    "takeDrive",  #501 (line in Coconut source)
    "dropDrive",  #502 (line in Coconut source)
    "isDrive",  #503 (line in Coconut source)
    "filename",  #504 (line in Coconut source)
    "dirname",  #505 (line in Coconut source)
    "splitExtension",  #506 (line in Coconut source)
    "fileExtension",  #507 (line in Coconut source)
    "addExtension",  #508 (line in Coconut source)
    "replaceExtension",  #509 (line in Coconut source)
    "SomeBase",  #510 (line in Coconut source)
    "prjSomeBase",  #511 (line in Coconut source)
    "mapSomeBase",  #512 (line in Coconut source)
    "parseSomeDir",  #513 (line in Coconut source)
    "parseSomeFile",  #514 (line in Coconut source)
    "fromSomeDir",  #515 (line in Coconut source)
    "fromSomeFile",  #516 (line in Coconut source)
    "SomeAbs",  #517 (line in Coconut source)
    "SomeRel", "_coconut_op_U3c_U2f_U3e"]  #518 (line in Coconut source)
