#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaede0e8c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/Dependency.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.Dependency: which libraries of which versions of a package
are needed.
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



from prelude.Distribution.CabalSpecVersion import CabalSpecV3_0  #6 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #7 (line in Coconut source)
from prelude.Distribution.Parsec import askCabalSpecVersion  #7 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #7 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #7 (line in Coconut source)
from prelude.Distribution.Parsec import parsecCommaNonEmpty  #7 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #14 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LMainLibName  #15 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LSubLibName  #15 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LibraryName  #15 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import prettyLibraryNames  #15 (line in Coconut source)
from prelude.Distribution.Types.PackageName import PackageName  #21 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #22 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import VersionRange  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import anyVersion  #23 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import isAnyVersionLight  #23 (line in Coconut source)
from prelude.Distribution.Version import simplifyVersionRange  #28 (line in Coconut source)
from prelude.Text.Parsec import between  #29 (line in Coconut source)
from prelude.Text.Parsec import char  #29 (line in Coconut source)
from prelude.Text.Parsec import option  #29 (line in Coconut source)
from prelude.Text.Parsec import spaces  #29 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #29 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #30 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #30 (line in Coconut source)
from prelude.Text.PrettyPrint import empty  #30 (line in Coconut source)
from prelude.base.classes import pure  #31 (line in Coconut source)
from prelude.base.deriving import Ord  #32 (line in Coconut source)
from prelude.base.deriving import Read  #32 (line in Coconut source)
from prelude.base.deriving import deriving  #32 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #33 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #33 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #33 (line in Coconut source)
from prelude.base.types import Unit  #34 (line in Coconut source)


@deriving(Ord, Read)  #37 (line in Coconut source)
class Dependency(_coconut.NamedTuple("Dependency", [("depPkgName", 'PackageName'), ("depVerRange", 'VersionRange'), ("depLibraries", 'frozenset[LibraryName]')])):  #38 (line in Coconut source)
    """
    data Dependency = Dependency PackageName VersionRange (NonEmptySet LibraryName)
        deriving (Eq, Ord, Show, Read)
    """  #46 (line in Coconut source)

    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('depPkgName', 'depVerRange', 'depLibraries')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        depPkgName: PackageName  #38 (line in Coconut source)
        depVerRange: VersionRange  #38 (line in Coconut source)
        depLibraries: frozenset[LibraryName]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (depPkgName, depVerRange, depLibraries,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

    @_coconut_tco  #48 (line in Coconut source)
    def __pretty__(self) -> Doc:  #48 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))(prettyLibraryNames(self.depPkgName, sorted(self.depLibraries)), (  #49 (line in Coconut source)
            empty if isAnyVersionLight(self.depVerRange) else pretty(self.depVerRange)))  #50 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def __parsec__() -> ParsecParser[Dependency]:  #54 (line in Coconut source)
        return _coconut_tail_call_of((bind))(parsec(PackageName),  #55 (line in Coconut source)
            (lambda name: (bind)(((_coconut_op_U3c_U2a)(option(mainLibSet, (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(char(":"), _guard), _sublibraries)), spaces)),  #56 (line in Coconut source)
                (lambda libs: option(anyVersion, parsec(VersionRange)).__fmap__(  #57 (line in Coconut source)
                    lambda vr: mkDependency(name, vr, libs))))))  #58 (line in Coconut source)


    #: mainLibSet :: NonEmptySet LibraryName

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('depPkgName', 'depVerRange', 'depLibraries'))  #55 (line in Coconut source)

mainLibSet: frozenset[LibraryName] = frozenset([LMainLibName(),])  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _canonical(name: PackageName, library: LibraryName) -> LibraryName:  #68 (line in Coconut source)
    if library == LSubLibName(UnqualComponentName(name.unPackageName)):  #70 (line in Coconut source)
        return _coconut_tail_call_of(LMainLibName)()  #69 (line in Coconut source)
    return library  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_canonical)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def mkDependency(  #75 (line in Coconut source)
    name: PackageName,  #76 (line in Coconut source)
    vr: VersionRange,  #77 (line in Coconut source)
    libraries: _coconut.typing.Iterable[LibraryName]  #78 (line in Coconut source)
    ) -> Dependency:  #79 (line in Coconut source)
    """
    mkDependency :: PackageName -> VersionRange -> NonEmptySet LibraryName -> Dependency
    -- a library with the package's name is its main one
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(Dependency)(name, vr, frozenset(_coconut.map(_coconut_partial(_canonical, name), libraries)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkDependency)  #75 (line in Coconut source)


_guard: ParsecParser[Unit] = (bind)(askCabalSpecVersion,  #87 (line in Coconut source)
    (lambda csv: pure(())  #88 (line in Coconut source)
    if csv >= CabalSpecV3_0()  #89 (line in Coconut source)
    else unexpected(  #90 (line in Coconut source)
        "Sublibrary dependency syntax used. "  #91 (line in Coconut source)
        + "To use this syntax the package needs to specify at least 'cabal-version: 3.0'. "  #92 (line in Coconut source)
        + "Alternatively, if you are depending on an internal library, you can write "  #93 (line in Coconut source)
        + "directly the library name as it were a package.")))  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)

_sublibrary: ParsecParser[LibraryName] = parsec(UnqualComponentName).__fmap__(  #98 (line in Coconut source)
    LSubLibName)  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)

_sublibraries: ParsecParser[frozenset[LibraryName]] = ((_coconut_op_U3c_U7c_U3e)(  #102 (line in Coconut source)
    _sublibrary.__fmap__(lambda library: frozenset([library,])),  #103 (line in Coconut source)
    between((_coconut_op_U2a_U3e)(  #104 (line in Coconut source)
        char("{"), spaces), (_coconut_op_U2a_U3e)(  #105 (line in Coconut source)
        spaces, char("}")),  #106 (line in Coconut source)
        parsecCommaNonEmpty(_sublibrary).__fmap__(frozenset))))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def simplifyDependency(dependency: Dependency) -> Dependency:  #112 (line in Coconut source)
    """
    simplifyDependency :: Dependency -> Dependency
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(dependency._replace)(depVerRange=simplifyVersionRange(dependency.depVerRange))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplifyDependency)  #112 (line in Coconut source)


__all__ = [  #119 (line in Coconut source)
    "Dependency",  #120 (line in Coconut source)
    "mainLibSet",  #121 (line in Coconut source)
    "mkDependency",  #122 (line in Coconut source)
    "simplifyDependency"]  #123 (line in Coconut source)
