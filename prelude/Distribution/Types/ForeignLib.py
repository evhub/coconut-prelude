#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5ed44177

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/ForeignLib.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.ForeignLib: a library of a package for programs in other
languages.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Distribution.ModuleName import ModuleName  #8 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #9 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #9 (line in Coconut source)
from prelude.Distribution.System import Linux  #10 (line in Coconut source)
from prelude.Distribution.System import OS  #10 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import BuildInfo  #11 (line in Coconut source)
from prelude.Distribution.Types.BuildInfo import emptyBuildInfo  #11 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibOption import ForeignLibOption  #12 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibType import ForeignLibType  #13 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibType import ForeignLibTypeUnknown  #13 (line in Coconut source)
from prelude.Distribution.Types.ForeignLibType import foreignLibTypeIsShared  #13 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #18 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import combineNames  #18 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #22 (line in Coconut source)
from prelude.Distribution.Types.Version import versionNumbers  #22 (line in Coconut source)
from prelude.Distribution.Utils.Path import RelativePath  #23 (line in Coconut source)
from prelude.Text.Parsec import _matching  #24 (line in Coconut source)
from prelude.Text.Parsec import char  #24 (line in Coconut source)
from prelude.Text.Parsec import option  #24 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #25 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #25 (line in Coconut source)
from prelude.base.classes import mappend  #26 (line in Coconut source)
from prelude.base.deriving import Ord  #27 (line in Coconut source)
from prelude.base.deriving import Read  #27 (line in Coconut source)
from prelude.base.deriving import deriving  #27 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #28 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.base.types import maybe  #29 (line in Coconut source)
from prelude.base.types import nothing  #29 (line in Coconut source)

_NONE: T.Any = []  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)
_UNNAMED = UnqualComponentName("")  #32 (line in Coconut source)


@deriving(Ord, Read)  #35 (line in Coconut source)
class LibVersionInfo(_coconut.NamedTuple("LibVersionInfo", [("current", 'int'), ("revision", 'int'), ("age", 'int')])):  #36 (line in Coconut source)
    """
    data LibVersionInfo deriving (Eq, Ord, Show, Read)
    mkLibVersionInfo :: (Int, Int, Int) -> LibVersionInfo
    -- a version as Libtool has them
    """  #41 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('current', 'revision', 'age')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        current: int  #36 (line in Coconut source)
        revision: int  #36 (line in Coconut source)
        age: int  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (current, revision, age,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    def __new__(cls, current: int, revision: int=0, age: int=0):  #36 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (current, revision, age))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #36 (line in Coconut source)
        _field_defaults = {"revision": __new__.__defaults__[0], "age": __new__.__defaults__[1]}  #36 (line in Coconut source)

    @_coconut_tco  #43 (line in Coconut source)
    def __pretty__(self) -> Doc:  #43 (line in Coconut source)
        return _coconut_tail_call_of(text)(f"{self.current}:{self.revision}:{self.age}")  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def __parsec__() -> ParsecParser[LibVersionInfo]:  #46 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_int,  #47 (line in Coconut source)
            (lambda c: (bind)(_after(0), (lambda r: _after(0).__fmap__(_coconut_partial(LibVersionInfo, c, r))))))  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('current', 'revision', 'age'))  #47 (line in Coconut source)

_int: ParsecParser[int] = _matching(r"[0-9]+").__fmap__(int)  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _after(default: int) -> ParsecParser[int]:  #55 (line in Coconut source)
    return _coconut_tail_call_of(option)(default, (_coconut_op_U2a_U3e)(char(":"), _int))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def mkLibVersionInfo(numbers: (_coconut.typing.Tuple[int, int, int])) -> LibVersionInfo:  #58 (line in Coconut source)
    """
    mkLibVersionInfo :: (Int, Int, Int) -> LibVersionInfo
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(LibVersionInfo)(*numbers)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLibVersionInfo)  #58 (line in Coconut source)


def libVersionInfoCRA(version: LibVersionInfo) -> (_coconut.typing.Tuple[int, int, int]):  #65 (line in Coconut source)
    """
    libVersionInfoCRA :: LibVersionInfo -> (Int, Int, Int)
    """  #68 (line in Coconut source)
    return (version.current, version.revision, version.age)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(libVersionInfoCRA)  #65 (line in Coconut source)


def libVersionNumber(version: LibVersionInfo) -> (_coconut.typing.Tuple[int, int, int]):  #72 (line in Coconut source)
    """
    libVersionNumber :: LibVersionInfo -> (Int, Int, Int)
    -- as the numbers after .so.
    """  #76 (line in Coconut source)
    return (libVersionMajor(version), version.age, version.revision)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(libVersionNumber)  #72 (line in Coconut source)


def libVersionNumberShow(version: LibVersionInfo) -> str:  #80 (line in Coconut source)
    """
    libVersionNumberShow :: LibVersionInfo -> String
    """  #83 (line in Coconut source)
    return (  #84 (line in Coconut source)
        ".".join(  #88 (line in Coconut source)
        (_coconut.map)(str,  #87 (line in Coconut source)
        (libVersionNumber)(version))))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(libVersionNumberShow)  #80 (line in Coconut source)


def libVersionMajor(version: LibVersionInfo) -> int:  #92 (line in Coconut source)
    """
    libVersionMajor :: LibVersionInfo -> Int
    """  #95 (line in Coconut source)
    return version.current - version.age  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(libVersionMajor)  #92 (line in Coconut source)


@deriving(Ord, Read)  #99 (line in Coconut source)
class ForeignLib(_coconut.NamedTuple("ForeignLib", [("foreignLibName", 'UnqualComponentName'), ("foreignLibType", 'ForeignLibType'), ("foreignLibOptions", '_coconut.typing.Sequence[ForeignLibOption]'), ("foreignLibBuildInfo", 'BuildInfo'), ("foreignLibVersionInfo", 'Maybe[LibVersionInfo]'), ("foreignLibVersionLinux", 'Maybe[Version]'), ("foreignLibModDefFile", '_coconut.typing.Sequence[RelativePath]')])):  #100 (line in Coconut source)
    """
    data ForeignLib = ForeignLib
        { foreignLibName :: UnqualComponentName, foreignLibType :: ForeignLibType
        , foreignLibOptions :: [ForeignLibOption], foreignLibBuildInfo :: BuildInfo
        , foreignLibVersionInfo :: Maybe LibVersionInfo
        , foreignLibVersionLinux :: Maybe Version
        , foreignLibModDefFile :: [RelativePath Source File] }
        deriving (Eq, Ord, Show, Read)
    """  #117 (line in Coconut source)

    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('foreignLibName', 'foreignLibType', 'foreignLibOptions', 'foreignLibBuildInfo', 'foreignLibVersionInfo', 'foreignLibVersionLinux', 'foreignLibModDefFile')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        foreignLibName: UnqualComponentName  #100 (line in Coconut source)
        foreignLibType: ForeignLibType  #100 (line in Coconut source)
        foreignLibOptions: _coconut.typing.Sequence[ForeignLibOption]  #100 (line in Coconut source)
        foreignLibBuildInfo: BuildInfo  #100 (line in Coconut source)
        foreignLibVersionInfo: Maybe[LibVersionInfo]  #100 (line in Coconut source)
        foreignLibVersionLinux: Maybe[Version]  #100 (line in Coconut source)
        foreignLibModDefFile: _coconut.typing.Sequence[RelativePath]  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foreignLibName, foreignLibType, foreignLibOptions, foreignLibBuildInfo, foreignLibVersionInfo, foreignLibVersionLinux, foreignLibModDefFile,) = _coconut.data_field_getters(7)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    def __new__(cls,  #100 (line in Coconut source)
        foreignLibName: UnqualComponentName=_UNNAMED,  #101 (line in Coconut source)
        foreignLibType: ForeignLibType=ForeignLibTypeUnknown(),  #102 (line in Coconut source)
        foreignLibOptions: _coconut.typing.Sequence[ForeignLibOption]=_NONE,  #103 (line in Coconut source)
        foreignLibBuildInfo: BuildInfo=emptyBuildInfo,  #104 (line in Coconut source)
        foreignLibVersionInfo: Maybe[LibVersionInfo]=nothing,  #105 (line in Coconut source)
        foreignLibVersionLinux: Maybe[Version]=nothing,  #106 (line in Coconut source)
        foreignLibModDefFile: _coconut.typing.Sequence[RelativePath]=_NONE):  #107 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (foreignLibName, foreignLibType, foreignLibOptions, foreignLibBuildInfo, foreignLibVersionInfo, foreignLibVersionLinux, foreignLibModDefFile))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #100 (line in Coconut source)
        _field_defaults = {"foreignLibName": __new__.__defaults__[0], "foreignLibType": __new__.__defaults__[1], "foreignLibOptions": __new__.__defaults__[2], "foreignLibBuildInfo": __new__.__defaults__[3], "foreignLibVersionInfo": __new__.__defaults__[4], "foreignLibVersionLinux": __new__.__defaults__[5], "foreignLibModDefFile": __new__.__defaults__[6]}  #100 (line in Coconut source)
    __record_syntax__ = True  #119 (line in Coconut source)

    @_coconut_tco  #121 (line in Coconut source)
    def __mappend__(self, other: ForeignLib) -> ForeignLib:  #121 (line in Coconut source)
        return _coconut_tail_call_of(ForeignLib)(  #122 (line in Coconut source)
            combineNames(  #123 (line in Coconut source)
                self.foreignLibName, other.foreignLibName, _UNNAMED, "foreign library"),  #124 (line in Coconut source)
            mappend(self.foreignLibType, other.foreignLibType),  #126 (line in Coconut source)
            [*self.foreignLibOptions, *other.foreignLibOptions],  #127 (line in Coconut source)
            mappend(self.foreignLibBuildInfo, other.foreignLibBuildInfo),  #128 (line in Coconut source)
            other.foreignLibVersionInfo or self.foreignLibVersionInfo,  #129 (line in Coconut source)
            other.foreignLibVersionLinux or self.foreignLibVersionLinux,  #130 (line in Coconut source)
            [*self.foreignLibModDefFile, *other.foreignLibModDefFile])  #131 (line in Coconut source)


    @staticmethod  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def __mempty__() -> ForeignLib:  #135 (line in Coconut source)
        return _coconut_tail_call_of(ForeignLib)()  #135 (line in Coconut source)


    #: emptyForeignLib :: ForeignLib

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foreignLibName', 'foreignLibType', 'foreignLibOptions', 'foreignLibBuildInfo', 'foreignLibVersionInfo', 'foreignLibVersionLinux', 'foreignLibModDefFile'))  #135 (line in Coconut source)

emptyForeignLib = ForeignLib()  #139 (line in Coconut source)


def foreignLibModules(library: ForeignLib) -> _coconut.typing.Sequence[ModuleName]:  #142 (line in Coconut source)
    """
    foreignLibModules :: ForeignLib -> [ModuleName]
    """  #145 (line in Coconut source)
    return library.foreignLibBuildInfo.otherModules  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foreignLibModules)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def foreignLibIsShared(library: ForeignLib) -> bool:  #149 (line in Coconut source)
    """
    foreignLibIsShared :: ForeignLib -> Bool
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(foreignLibTypeIsShared)(library.foreignLibType)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foreignLibIsShared)  #149 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def foreignLibVersion(library: ForeignLib, system: OS) -> _coconut.typing.Sequence[int]:  #156 (line in Coconut source)
        """
    foreignLibVersion :: ForeignLib -> OS -> [Int]
    -- the numbers after .so., on Linux
    """  #156 (line in Coconut source)


        _coconut_case_fields_0 = _coconut_match_fields(None, Linux, 'Linux', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Linux, _coconut.typing.cast(Linux, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #164 (line in Coconut source)
        if _coconut.is_instance(system, _coconut_case_instance_0):  #164 (line in Coconut source)
            return maybe(  #164 (line in Coconut source)
                maybe([], lambda info: list(libVersionNumber(info)), library.foreignLibVersionInfo),  #165 (line in Coconut source)
                versionNumbers,  #166 (line in Coconut source)
                library.foreignLibVersionLinux)  #167 (line in Coconut source)
        return []  #169 (line in Coconut source)


else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('2 library, system', {"library": 'ForeignLib', "system": 'OS', "return": '_coconut.typing.Sequence[int]'})  #156 (line in Coconut source)
    def foreignLibVersion(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        """
    foreignLibVersion :: ForeignLib -> OS -> [Int]
    -- the numbers after .so., on Linux
    """  #156 (line in Coconut source)


        _coconut_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("library" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_library = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Linux if TYPE_CHECKING or _coconut_type(Linux) is _coconut_type else _coconut_checkable(Linux)):  #164 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Linux, 'Linux', 0)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #164 (line in Coconut source)
                        _coconut_match_check_0 = None  #164 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Linux, 'Linux', 0, ())  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                library = _coconut_match_set_name_library  #164 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(  #164 (line in Coconut source)
                    maybe([], lambda info: list(libVersionNumber(info)), library.foreignLibVersionInfo),  #165 (line in Coconut source)
                    versionNumbers,  #166 (line in Coconut source)
                    library.foreignLibVersionLinux)  #167 (line in Coconut source)

        if not _coconut_match_check_0:  #169 (line in Coconut source)
            if _coconut_match_args_len == 2:  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_0 = True  #169 (line in Coconut source)
            if _coconut_match_check_0:  #169 (line in Coconut source)

                return []  #169 (line in Coconut source)



        if not _coconut_match_check_0:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foreignLibVersion', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #156 (line in Coconut source)




__all__ = [  #172 (line in Coconut source)
    "emptyForeignLib",  #173 (line in Coconut source)
    "ForeignLib",  #174 (line in Coconut source)
    "foreignLibIsShared",  #175 (line in Coconut source)
    "foreignLibModules",  #176 (line in Coconut source)
    "foreignLibVersion",  #177 (line in Coconut source)
    "LibVersionInfo",  #178 (line in Coconut source)
    "libVersionInfoCRA",  #179 (line in Coconut source)
    "libVersionMajor",  #180 (line in Coconut source)
    "libVersionNumber",  #181 (line in Coconut source)
    "libVersionNumberShow",  #182 (line in Coconut source)
    "mkLibVersionInfo"]  #183 (line in Coconut source)
