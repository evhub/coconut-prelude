#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1dc40651

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/SPDX/LicenseId.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.SPDX.LicenseId: SPDX's identifiers of licenses, such as
BSD-3-Clause.

    licenseName(LicenseId("MIT"))  # "MIT License"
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.Distribution.CabalSpecVersion import cabalSpecLatest  #10 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #11 (line in Coconut source)
from prelude.Distribution.Parsec import askCabalSpecVersion  #11 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #11 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseListVersion import LicenseListVersion  #16 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseListVersion import cabalSpecVersionToSPDXListVersion  #16 (line in Coconut source)
from prelude.Text.Parsec import _matching  #20 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #20 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #21 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #21 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.deriving import Ord  #23 (line in Coconut source)
from prelude.base.deriving import Read  #23 (line in Coconut source)
from prelude.base.deriving import deriving  #23 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Nothing  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)


@deriving(Ord, Read)  #27 (line in Coconut source)
class LicenseId(_coconut.NamedTuple("LicenseId", [("licenseId", 'str')])):  #28 (line in Coconut source)
    """
    data LicenseId = N_0BSD | AAL | ... | ZPL_2_1
        deriving (Eq, Ord, Show, Read)
    -- each by its identifier; mkLicenseId says if there is one
    """  #33 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('licenseId',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        licenseId: str  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (licenseId,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    @_coconut_tco  #35 (line in Coconut source)
    def __pretty__(self) -> Doc:  #35 (line in Coconut source)
        return _coconut_tail_call_of(text)(self.licenseId)  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __parsec__() -> ParsecParser[LicenseId]:  #38 (line in Coconut source)
        return _coconut_tail_call_of((bind))(askCabalSpecVersion,  #39 (line in Coconut source)
            (lambda version: (bind)(_matching(r"[A-Za-z0-9.-]+"),  #40 (line in Coconut source)
                (lambda name: licenseIdNamed(cabalSpecVersionToSPDXListVersion(version), name)))))  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('licenseId',))  #39 (line in Coconut source)

class _Entry(_coconut.NamedTuple("_Entry", [("name", 'str'), ("osi", 'bool'), ("fsf", 'bool'), ("since", 'LicenseListVersion'), ("until", 'LicenseListVersion')])):  #46 (line in Coconut source)
    """
    What the list has about a license: its name, whether OSI approves it and
    FSF calls it free, and the first and last version that it's in.
    """  #56 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('name', 'osi', 'fsf', 'since', 'until')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        name: str  #46 (line in Coconut source)
        osi: bool  #46 (line in Coconut source)
        fsf: bool  #46 (line in Coconut source)
        since: LicenseListVersion  #46 (line in Coconut source)
        until: LicenseListVersion  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, osi, fsf, since, until,) = _coconut.data_field_getters(5)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'osi', 'fsf', 'since', 'until'))  #46 (line in Coconut source)

_LAST = cabalSpecVersionToSPDXListVersion(cabalSpecLatest)  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _version(s: str, default: LicenseListVersion) -> LicenseListVersion:  #62 (line in Coconut source)
    if s:  #63 (line in Coconut source)
        return _coconut_tail_call_of(LicenseListVersion)(*map(int, s.split(".")))  #63 (line in Coconut source)
    return default  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_version)  #62 (line in Coconut source)


def _entries(table: str) -> T.Dict[str, _Entry]:  #66 (line in Coconut source)
    return {  #67 (line in Coconut source)
        name_: _Entry(  #68 (line in Coconut source)
            title,  #69 (line in Coconut source)
            "o" in flags,  #70 (line in Coconut source)
            "f" in flags,  #71 (line in Coconut source)
            _version(since, LicenseListVersion(3, 0)),  #72 (line in Coconut source)
            _version(until, _LAST))  #73 (line in Coconut source)
        for line in table.strip().split("\n")  #75 (line in Coconut source)
        for name_, title, flags, versions, *_rest in [(line + "|||").split("|"),]  #76 (line in Coconut source)
        for since, _sep, until in [versions.partition("-"),]}  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #66 (line in Coconut source)


def _listed(  #81 (line in Coconut source)
    entries: T.Mapping[str, _Entry],  #82 (line in Coconut source)
    version: LicenseListVersion,  #83 (line in Coconut source)
    name_: str  #84 (line in Coconut source)
    ) -> bool:  #85 (line in Coconut source)
    return name_ in entries and entries[name_].since <= version <= entries[name_].until  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def mkLicenseId(version: LicenseListVersion, name_: str) -> Maybe[LicenseId]:  #89 (line in Coconut source)
    """
    mkLicenseId :: LicenseListVersion -> String -> Maybe LicenseId
    -- the license, if it's in that version of the list
    """  #93 (line in Coconut source)
    if _listed(_LICENSES, version, name_):  #94 (line in Coconut source)
        return _coconut_tail_call_of(Just)(LicenseId(name_))  #94 (line in Coconut source)
    return nothing  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLicenseId)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def licenseIdNamed(version: LicenseListVersion, name_: str) -> ParsecParser[LicenseId]:  #97 (line in Coconut source)
    """
    The license, or an error that says what to write instead.
    """  #100 (line in Coconut source)
    _coconut_case_match_to_0 = mkLicenseId(version, name_)  #101 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #102 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #102 (line in Coconut source)
        _coconut_match_set_name_license_ = _coconut.unmatched  #102 (line in Coconut source)
        license_ = _coconut.unmatched  #102 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #102 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #102 (line in Coconut source)
            _coconut_match_set_name_license_ = _coconut_match_temp_0[0]  #102 (line in Coconut source)
            _coconut_case_match_check_0 = True  #102 (line in Coconut source)
    if _coconut_case_match_check_0:  #102 (line in Coconut source)
        license_ = _coconut_match_set_name_license_  #102 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
        return _coconut_tail_call_of(pure)(license_)  #102 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #103 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #103 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #103 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #103 (line in Coconut source)
                _coconut_case_match_check_0 = True  #103 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #103 (line in Coconut source)
            return _coconut_tail_call_of(unexpected)(  #103 (line in Coconut source)
                f"Unknown SPDX license identifier: '{name_}' {licenseIdMigrationMessage(name_)}")  #104 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #101 (line in Coconut source)
        if TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #101 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #101 (line in Coconut source)
                _coconut.match_already_handled()  #101 (line in Coconut source)
            else:  #101 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #101 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #101 (line in Coconut source)

    raise _coconut_MatchError('match mkLicenseId(version, name_):', _coconut_case_match_to_0)  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(licenseIdNamed)  #97 (line in Coconut source)


def licenseIdList(version: LicenseListVersion) -> _coconut.typing.Sequence[LicenseId]:  #108 (line in Coconut source)
    """
    licenseIdList :: LicenseListVersion -> [LicenseId]
    """  #111 (line in Coconut source)
    return [LicenseId(name_) for name_ in _LICENSES if _listed(_LICENSES, version, name_)]  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(licenseIdList)  #108 (line in Coconut source)


def licenseName(license_: LicenseId) -> str:  #115 (line in Coconut source)
    """
    licenseName :: LicenseId -> String
    """  #118 (line in Coconut source)
    return _LICENSES[license_.licenseId].name  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(licenseName)  #115 (line in Coconut source)


def licenseIsOsiApproved(license_: LicenseId) -> bool:  #122 (line in Coconut source)
    """
    licenseIsOsiApproved :: LicenseId -> Bool
    -- whether the Open Source Initiative approves it
    """  #126 (line in Coconut source)
    return _LICENSES[license_.licenseId].osi  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(licenseIsOsiApproved)  #122 (line in Coconut source)


def licenseIsFsfLibre(license_: LicenseId) -> bool:  #130 (line in Coconut source)
    """
    licenseIsFsfLibre :: LicenseId -> Bool
    -- whether the Free Software Foundation calls it free
    """  #134 (line in Coconut source)
    return _LICENSES[license_.licenseId].fsf  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(licenseIsFsfLibre)  #130 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    def licenseIdMigrationMessage(name: str) -> str:  #138 (line in Coconut source)
        """
    licenseIdMigrationMessage :: String -> String
    -- what to write for a license that was called something else before
    """  #138 (line in Coconut source)


        if name in ("GPL-2.0", "GPL-3.0", "LGPL-2.1", "LGPL-3.0", "AGPL-3.0"):  #146 (line in Coconut source)
            return ("SPDX license list 3.0 deprecated suffixless variants of GNU family of "  #147 (line in Coconut source)
                + f"licenses. Use {name}-only or {name}-or-later.")  #148 (line in Coconut source)
        if name == "BSD3":  #150 (line in Coconut source)
            return "Do you mean BSD-3-Clause?"  #150 (line in Coconut source)
        if name == "BSD2":  #151 (line in Coconut source)
            return "Do you mean BSD-2-Clause?"  #151 (line in Coconut source)
        if name == "AllRightsReserved":  #152 (line in Coconut source)
            return "You can use NONE as a value of license field."  #152 (line in Coconut source)
        if name == "OtherLicense":  #153 (line in Coconut source)
            return ("SPDX license list contains plenty of licenses. See https://spdx.org/licenses/. "  #154 (line in Coconut source)
                + "Also they can be combined into complex expressions with AND and OR.")  #155 (line in Coconut source)
        if name == "PublicDomain":  #157 (line in Coconut source)
            return ("Public Domain is a complex matter. See "  #158 (line in Coconut source)
                + "https://wiki.spdx.org/view/Legal_Team/Decisions/Dealing_with_Public_Domain_within_SPDX_Files. "  #159 (line in Coconut source)
                + "Consider using a proper license.")  #160 (line in Coconut source)
        return ""  #162 (line in Coconut source)


#: each license's identifier and name, o if OSI approves it, f if FSF calls it
#: free, and the versions of the list that it's in, if it isn't in all of them
else:  #138 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'str', "return": 'str'})  #138 (line in Coconut source)
    def licenseIdMigrationMessage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """
    licenseIdMigrationMessage :: String -> String
    -- what to write for a license that was called something else before
    """  #138 (line in Coconut source)


        _coconut_match_check_0 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #138 (line in Coconut source)
        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #146 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_2  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                name = _coconut_match_set_name_name  #146 (line in Coconut source)
                if name in ("GPL-2.0", "GPL-3.0", "LGPL-2.1", "LGPL-3.0", "AGPL-3.0"):  #146 (line in Coconut source)

                    return ("SPDX license list 3.0 deprecated suffixless variants of GNU family of "  #147 (line in Coconut source)
                        + f"licenses. Use {name}-only or {name}-or-later.")  #148 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    _coconut_match_check_0 = False  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                if _coconut_match_args[0] == "BSD3":  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)

                return "Do you mean BSD-3-Clause?"  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                if _coconut_match_args[0] == "BSD2":  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)

                return "Do you mean BSD-2-Clause?"  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                if _coconut_match_args[0] == "AllRightsReserved":  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)

                return "You can use NONE as a value of license field."  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                if _coconut_match_args[0] == "OtherLicense":  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)

                return ("SPDX license list contains plenty of licenses. See https://spdx.org/licenses/. "  #154 (line in Coconut source)
                    + "Also they can be combined into complex expressions with AND and OR.")  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                if _coconut_match_args[0] == "PublicDomain":  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)

                return ("Public Domain is a complex matter. See "  #158 (line in Coconut source)
                    + "https://wiki.spdx.org/view/Legal_Team/Decisions/Dealing_with_Public_Domain_within_SPDX_Files. "  #159 (line in Coconut source)
                    + "Consider using a proper license.")  #160 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)

                return ""  #162 (line in Coconut source)





        if _coconut_match_check_0 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def licenseIdMigrationMessage', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




_LICENSES = _entries("""
0BSD|BSD Zero Clause License|o
3D-Slicer-1.0|3D Slicer License v1.0||3.25-
AAL|Attribution Assurance License|o
Abstyles|Abstyles License
AdaCore-doc|AdaCore Doc License||3.23-
Adobe-2006|Adobe Systems Incorporated Source Code License Agreement
Adobe-Display-PostScript|Adobe Display PostScript License||3.23-
Adobe-Glyph|Adobe Glyph List License
Adobe-Utopia|Adobe Utopia Font License||3.23-
ADSL|Amazon Digital Services License
Advanced-Cryptics-Dictionary|Advanced Cryptics Dictionary License||3.28-
AFL-1.1|Academic Free License v1.1|of
AFL-1.2|Academic Free License v1.2|of
AFL-2.0|Academic Free License v2.0|of
AFL-2.1|Academic Free License v2.1|of
AFL-3.0|Academic Free License v3.0|of
Afmparse|Afmparse License
AGPL-1.0|Affero General Public License v1.0|f|3.0-3.0
AGPL-1.0-only|Affero General Public License v1.0 only||3.2-
AGPL-1.0-or-later|Affero General Public License v1.0 or later||3.2-
AGPL-3.0-only|GNU Affero General Public License v3.0 only|of
AGPL-3.0-or-later|GNU Affero General Public License v3.0 or later|of
Aladdin|Aladdin Free Public License
ALGLIB-Documentation|ALGLIB Documentation License|o|3.28-
AMD-newlib|AMD newlib License||3.25-
AMDPLPA|AMD's plpa_map.c License
AML-glslang|AML glslang variant License||3.23-
AML|Apple MIT License
AMPAS|Academy of Motion Picture Arts and Sciences BSD
ANTLR-PD-fallback|ANTLR Software Rights Notice with license fallback||3.16-
ANTLR-PD|ANTLR Software Rights Notice
any-OSI-perl-modules|Any OSI License - Perl Modules||3.26-
any-OSI|Any OSI License||3.25-
Apache-1.0|Apache License 1.0|f
Apache-1.1|Apache License 1.1|of
Apache-2.0|Apache License 2.0|of
APAFML|Adobe Postscript AFM License
APL-1.0|Adaptive Public License 1.0|o
App-s2p|App::s2p License||3.16-
APSL-1.0|Apple Public Source License 1.0|o
APSL-1.1|Apple Public Source License 1.1|o
APSL-1.2|Apple Public Source License 1.2|o
APSL-2.0|Apple Public Source License 2.0|of
Arphic-1999|Arphic Public License||3.23-
Artistic-1.0-cl8|Artistic License 1.0 w/clause 8|o
Artistic-1.0-Perl|Artistic License 1.0 (Perl)|o
Artistic-1.0|Artistic License 1.0|o
Artistic-2.0|Artistic License 2.0|of
Artistic-dist|Artistic License 1.0 (dist)||3.26-
Aspell-RU|Aspell Russian License||3.26-
ASWF-Digital-Assets-1.0|ASWF Digital Assets License version 1.0||3.23-
ASWF-Digital-Assets-1.1|ASWF Digital Assets License 1.1||3.23-
Baekmuk|Baekmuk License||3.23-
Bahyph|Bahyph License
Barr|Barr License
bcrypt-Solar-Designer|bcrypt Solar Designer License||3.23-
Beerware|Beerware License
Bitstream-Charter|Bitstream Charter Font License||3.23-
Bitstream-Vera|Bitstream Vera Font License||3.23-
BitTorrent-1.0|BitTorrent Open Source License v1.0
BitTorrent-1.1|BitTorrent Open Source License v1.1|f
blessing|SQLite Blessing||3.6-
BlueOak-1.0.0|Blue Oak Model License 1.0.0|o|3.6-
Boehm-GC-without-fee|Boehm-Demers-Weiser GC License (without fee)||3.26-
Boehm-GC|Boehm-Demers-Weiser GC License||3.23-
BOLA-1.1|Buena Onda License Agreement v1.1||3.28-
Borceux|Borceux license
Brian-Gladman-2-Clause|Brian Gladman 2-Clause License||3.23-
Brian-Gladman-3-Clause|Brian Gladman 3-Clause License||3.23-
BSD-1-Clause|BSD 1-Clause License|o
BSD-2-Clause-FreeBSD|BSD 2-Clause FreeBSD License|f|3.0-3.9
BSD-2-Clause-NetBSD|BSD 2-Clause NetBSD License||3.0-3.6
BSD-2-Clause-Darwin|BSD 2-Clause - Ian Darwin variant||3.23-
BSD-2-Clause-first-lines|BSD 2-Clause - first lines requirement||3.25-
BSD-2-Clause-Patent|BSD-2-Clause Plus Patent License|o
BSD-2-Clause-pkgconf-disclaimer|BSD 2-Clause pkgconf disclaimer variant||3.26-
BSD-2-Clause-Views|BSD 2-Clause with views sentence||3.10-
BSD-2-Clause|BSD 2-Clause "Simplified" License|of
BSD-3-Clause-acpica|BSD 3-Clause acpica variant||3.23-
BSD-3-Clause-Attribution|BSD with attribution
BSD-3-Clause-Clear|BSD 3-Clause Clear License|f
BSD-3-Clause-flex|BSD 3-Clause Flex variant||3.23-
BSD-3-Clause-HP|Hewlett-Packard BSD variant license||3.23-
BSD-3-Clause-LBNL|Lawrence Berkeley National Labs BSD variant license|o
BSD-3-Clause-Modification|BSD 3-Clause Modification||3.16-
BSD-3-Clause-No-Military-License|BSD 3-Clause No Military License||3.16-
BSD-3-Clause-No-Nuclear-License-2014|BSD 3-Clause No Nuclear License 2014
BSD-3-Clause-No-Nuclear-License|BSD 3-Clause No Nuclear License
BSD-3-Clause-No-Nuclear-Warranty|BSD 3-Clause No Nuclear Warranty
BSD-3-Clause-Open-MPI|BSD 3-Clause Open MPI variant|o|3.6-
BSD-3-Clause-Sun|BSD 3-Clause Sun Microsystems||3.23-
BSD-3-Clause-Tso|BSD 3-Clause Tso variant||3.28-
BSD-3-Clause|BSD 3-Clause "New" or "Revised" License|of
BSD-4-Clause-Shortened|BSD 4 Clause Shortened||3.16-
BSD-4-Clause-UC|BSD-4-Clause (University of California-Specific)
BSD-4-Clause|BSD 4-Clause "Original" or "Old" License|f
BSD-4.3RENO|BSD 4.3 RENO License||3.23-
BSD-4.3TAHOE|BSD 4.3 TAHOE License||3.23-
BSD-Advertising-Acknowledgement|BSD Advertising Acknowledgement License||3.23-
BSD-Attribution-HPND-disclaimer|BSD with Attribution and HPND disclaimer||3.23-
BSD-Inferno-Nettverk|BSD-Inferno-Nettverk||3.23-
BSD-Mark-Modifications|BSD Mark Modifications License||3.28-
BSD-Protection|BSD Protection License
BSD-Source-beginning-file|BSD Source Code Attribution - beginning of file variant||3.23-
BSD-Source-Code|BSD Source Code Attribution
BSD-Systemics-W3Works|Systemics W3Works BSD variant license||3.23-
BSD-Systemics|Systemics BSD variant license||3.23-
BSL-1.0|Boost Software License 1.0|of
bzip2-1.0.5|bzip2 and libbzip2 License v1.0.5||3.0-3.10
Buddy|Buddy License||3.28-
BUSL-1.1|Business Source License 1.1||3.16-
bzip2-1.0.6|bzip2 and libbzip2 License v1.0.6
C-UDA-1.0|Computational Use of Data Agreement v1.0||3.16-
CAL-1.0-Combined-Work-Exception|Cryptographic Autonomy License 1.0 (Combined Work Exception)|o|3.9-
CAL-1.0|Cryptographic Autonomy License 1.0|o|3.9-
Caldera-no-preamble|Caldera License (without preamble)||3.23-
Caldera|Caldera License
CAPEC-tou|Common Attack    Pattern Enumeration and Classification License||3.28-
Catharon|Catharon License||3.25-
CATOSL-1.1|Computer Associates Trusted Open Source License 1.1|o
CC-BY-1.0|Creative Commons Attribution 1.0 Generic
CC-BY-2.0|Creative Commons Attribution 2.0 Generic
CC-BY-2.5-AU|Creative Commons Attribution 2.5 Australia||3.16-
CC-BY-2.5|Creative Commons Attribution 2.5 Generic
CC-BY-3.0-AT|Creative Commons Attribution 3.0 Austria||3.10-
CC-BY-3.0-AU|Creative Commons Attribution 3.0 Australia||3.23-
CC-BY-3.0-DE|Creative Commons Attribution 3.0 Germany||3.16-
CC-BY-3.0-IGO|Creative Commons Attribution 3.0 IGO||3.23-
CC-BY-3.0-NL|Creative Commons Attribution 3.0 Netherlands||3.16-
CC-BY-3.0-US|Creative Commons Attribution 3.0 United States||3.16-
CC-BY-3.0|Creative Commons Attribution 3.0 Unported
CC-BY-4.0|Creative Commons Attribution 4.0 International|f
CC-BY-NC-1.0|Creative Commons Attribution Non Commercial 1.0 Generic
CC-BY-NC-2.0|Creative Commons Attribution Non Commercial 2.0 Generic
CC-BY-NC-2.5|Creative Commons Attribution Non Commercial 2.5 Generic
CC-BY-NC-3.0-DE|Creative Commons Attribution Non Commercial 3.0 Germany||3.16-
CC-BY-NC-3.0|Creative Commons Attribution Non Commercial 3.0 Unported
CC-BY-NC-4.0|Creative Commons Attribution Non Commercial 4.0 International
CC-BY-NC-ND-1.0|Creative Commons Attribution Non Commercial No Derivatives 1.0 Generic
CC-BY-NC-ND-2.0|Creative Commons Attribution Non Commercial No Derivatives 2.0 Generic
CC-BY-NC-ND-2.5|Creative Commons Attribution Non Commercial No Derivatives 2.5 Generic
CC-BY-NC-ND-3.0-DE|Creative Commons Attribution Non Commercial No Derivatives 3.0 Germany||3.16-
CC-BY-NC-ND-3.0-IGO|Creative Commons Attribution Non Commercial No Derivatives 3.0 IGO||3.10-
CC-BY-NC-ND-3.0|Creative Commons Attribution Non Commercial No Derivatives 3.0 Unported
CC-BY-NC-ND-4.0|Creative Commons Attribution Non Commercial No Derivatives 4.0 International
CC-BY-NC-SA-1.0|Creative Commons Attribution Non Commercial Share Alike 1.0 Generic
CC-BY-NC-SA-2.0-DE|Creative Commons Attribution Non Commercial Share Alike 2.0 Germany||3.23-
CC-BY-NC-SA-2.0-FR|Creative Commons Attribution-NonCommercial-ShareAlike 2.0 France||3.16-
CC-BY-NC-SA-2.0-UK|Creative Commons Attribution Non Commercial Share Alike 2.0 England and Wales||3.16-
CC-BY-NC-SA-2.0|Creative Commons Attribution Non Commercial Share Alike 2.0 Generic
CC-BY-NC-SA-2.5|Creative Commons Attribution Non Commercial Share Alike 2.5 Generic
CC-BY-NC-SA-3.0-DE|Creative Commons Attribution Non Commercial Share Alike 3.0 Germany||3.16-
CC-BY-NC-SA-3.0-IGO|Creative Commons Attribution Non Commercial Share Alike 3.0 IGO||3.16-
CC-BY-NC-SA-3.0|Creative Commons Attribution Non Commercial Share Alike 3.0 Unported
CC-BY-NC-SA-4.0|Creative Commons Attribution Non Commercial Share Alike 4.0 International
CC-BY-ND-1.0|Creative Commons Attribution No Derivatives 1.0 Generic
CC-BY-ND-2.0|Creative Commons Attribution No Derivatives 2.0 Generic
CC-BY-ND-2.5|Creative Commons Attribution No Derivatives 2.5 Generic
CC-BY-ND-3.0-DE|Creative Commons Attribution No Derivatives 3.0 Germany||3.16-
CC-BY-ND-3.0|Creative Commons Attribution No Derivatives 3.0 Unported
CC-BY-ND-4.0|Creative Commons Attribution No Derivatives 4.0 International
CC-BY-SA-1.0|Creative Commons Attribution Share Alike 1.0 Generic
CC-BY-SA-2.0-UK|Creative Commons Attribution Share Alike 2.0 England and Wales||3.16-
CC-BY-SA-2.0|Creative Commons Attribution Share Alike 2.0 Generic
CC-BY-SA-2.1-JP|Creative Commons Attribution Share Alike 2.1 Japan||3.16-
CC-BY-SA-2.5|Creative Commons Attribution Share Alike 2.5 Generic
CC-BY-SA-3.0-AT|Creative Commons Attribution Share Alike 3.0 Austria||3.10-
CC-BY-SA-3.0-DE|Creative Commons Attribution Share Alike 3.0 Germany||3.16-
CC-BY-SA-3.0-IGO|Creative Commons Attribution-ShareAlike 3.0 IGO||3.23-
CC-BY-SA-3.0|Creative Commons Attribution Share Alike 3.0 Unported
CC-BY-SA-4.0|Creative Commons Attribution Share Alike 4.0 International|f
CC-PDDC|Creative Commons Public Domain Dedication and Certification||3.6-
CC-PDM-1.0|Creative    Commons Public Domain Mark 1.0 Universal||3.26-
CC-SA-1.0|Creative Commons Share Alike 1.0 Generic||3.26-
CC0-1.0|Creative Commons Zero v1.0 Universal|f
CDDL-1.0|Common Development and Distribution License 1.0|of
CDDL-1.1|Common Development and Distribution License 1.1
CDL-1.0|Common Documentation License 1.0||3.16-
CDLA-Permissive-1.0|Community Data License Agreement Permissive 1.0
CDLA-Permissive-2.0|Community Data License Agreement Permissive 2.0||3.16-
CDLA-Sharing-1.0|Community Data License Agreement Sharing 1.0
CECILL-1.0|CeCILL Free Software License Agreement v1.0
CECILL-1.1|CeCILL Free Software License Agreement v1.1
CECILL-2.0|CeCILL Free Software License Agreement v2.0|f
CECILL-2.1|CeCILL Free Software License Agreement v2.1|o
CECILL-B|CeCILL-B Free Software License Agreement|f
CECILL-C|CeCILL-C Free Software License Agreement|f
CERN-OHL-1.1|CERN Open Hardware Licence v1.1||3.6-
CERN-OHL-1.2|CERN Open Hardware Licence v1.2||3.6-
CERN-OHL-P-2.0|CERN Open Hardware Licence Version 2 - Permissive|o|3.9-
CERN-OHL-S-2.0|CERN Open Hardware Licence Version 2 - Strongly Reciprocal|o|3.9-
CERN-OHL-W-2.0|CERN Open Hardware Licence Version 2 - Weakly Reciprocal|o|3.9-
CFITSIO|CFITSIO License||3.23-
check-cvs|check-cvs License||3.23-
checkmk|Checkmk License||3.23-
ClArtistic|Clarified Artistic License|f
Clips|Clips License||3.23-
CMU-Mach-nodoc|CMU    Mach - no notices-in-documentation variant||3.23-
CMU-Mach|CMU Mach License||3.23-
CNRI-Jython|CNRI Jython License
CNRI-Python-GPL-Compatible|CNRI Python Open Source GPL Compatible License Agreement
CNRI-Python|CNRI Python License|o
COIL-1.0|Copyfree Open Innovation License||3.16-
Community-Spec-1.0|Community Specification License 1.0||3.16-
Condor-1.1|Condor Public License v1.1|f
copyleft-next-0.3.0|copyleft-next 0.3.0||3.6-
copyleft-next-0.3.1|copyleft-next 0.3.1||3.6-
Cornell-Lossless-JPEG|Cornell Lossless JPEG License||3.23-
CPAL-1.0|Common Public Attribution License 1.0|of
CPL-1.0|Common Public License 1.0|of
CPOL-1.02|Code Project Open License 1.02
Cronyx|Cronyx License||3.23-
Crossword|Crossword License
CryptoSwift|CryptoSwift License||3.26-
CrystalStacker|CrystalStacker License
CUA-OPL-1.0|CUA Office Public License v1.0|o
Cube|Cube License
curl|curl License
cve-tou|Common Vulnerability Enumeration ToU License||3.25-
D-FSL-1.0|Deutsche Freie Software Lizenz
DEC-3-Clause|DEC 3-Clause License||3.23-
diffmark|diffmark license
DL-DE-BY-2.0|Data licence Germany – attribution – version 2.0||3.16-
DL-DE-ZERO-2.0|Data licence Germany – zero – version 2.0||3.23-
DocBook-DTD|DocBook DTD License||3.26-
DocBook-Schema|DocBook Schema License||3.25-
DocBook-Stylesheet|DocBook Stylesheet License||3.26-
DocBook-XML|DocBook XML License||3.25-
DOC|DOC License
Dotseqn|Dotseqn License
DRL-1.0|Detection Rule License 1.0||3.16-
DRL-1.1|Detection Rule License 1.1||3.23-
DSDP|DSDP License
dtoa|David M. Gay dtoa License||3.23-
dvipdfm|dvipdfm License
ECL-1.0|Educational Community License v1.0|o
ECL-2.0|Educational Community License v2.0|of
EFL-1.0|Eiffel Forum License v1.0|o
EFL-2.0|Eiffel Forum License v2.0|of
eGenix|eGenix.com Public License 1.1.0
Elastic-2.0|Elastic License 2.0||3.16-
Entessa|Entessa Public License v1.0|o
EPICS|EPICS Open License||3.10-
EPL-1.0|Eclipse Public License 1.0|of
EPL-2.0|Eclipse Public License 2.0|of
ErlPL-1.1|Erlang Public License v1.1
ESA-PL-permissive-2.4|European Space Agency Public License – v2.4 – Permissive (Type 3)||3.28-
ESA-PL-strong-copyleft-2.4|European Space Agency Public License (ESA-PL) - V2.4 - Strong Copyleft (Type 1)||3.28-
ESA-PL-weak-copyleft-2.4|European Space Agency Public License – v2.4 – Weak Copyleft (Type 2)||3.28-
etalab-2.0|Etalab Open License 2.0||3.9-
EUDatagrid|EU DataGrid Software License|of
EUPL-1.0|European Union Public License 1.0
EUPL-1.1|European Union Public License 1.1|of
EUPL-1.2|European Union Public License 1.2|of
Eurosym|Eurosym License
Fair|Fair License|o
FBM|Fuzzy Bitmap License||3.23-
FDK-AAC|Fraunhofer FDK AAC Codec Library||3.16-
Ferguson-Twofish|Ferguson Twofish License||3.23-
Frameworx-1.0|Frameworx Open License 1.0|o
FreeBSD-DOC|FreeBSD Documentation License||3.16-
FreeImage|FreeImage Public License v1.0
FSFAP-no-warranty-disclaimer|FSF All Permissive License (without Warranty)||3.23-
FSFAP|FSF All Permissive License|f
FSFULLRSD|FSF Unlimited License (with License Retention and Short Disclaimer)||3.26-
FSFULLRWD|FSF Unlimited License (With License Retention and Warranty Disclaimer)||3.23-
FSFULLR|FSF Unlimited License (with License Retention)
FSFUL|FSF Unlimited License
FSL-1.1-ALv2|Functional Source License, Version 1.1, ALv2 Future License||3.26-
FSL-1.1-MIT|Functional Source License, Version 1.1, MIT Future License||3.26-
FTL|Freetype Project License|f
Furuseth|Furuseth License||3.23-
fwlw|fwlw License||3.23-
Game-Programming-Gems|Game Programming Gems License||3.26-
GCR-docs|Gnome GCR Documentation License||3.23-
GD|GD License||3.16-
generic-xts|Generic XTS License||3.26-
GFDL-1.1-invariants-only|GNU Free Documentation License v1.1 only - invariants||3.10-
GFDL-1.1-invariants-or-later|GNU Free Documentation License v1.1 or later - invariants||3.10-
GFDL-1.1-no-invariants-only|GNU Free Documentation License v1.1 only - no invariants||3.10-
GFDL-1.1-no-invariants-or-later|GNU Free Documentation License v1.1 or later - no invariants||3.10-
GFDL-1.1-only|GNU Free Documentation License v1.1 only|f
GFDL-1.1-or-later|GNU Free Documentation License v1.1 or later|f
GFDL-1.2-invariants-only|GNU Free Documentation License v1.2 only - invariants||3.10-
GFDL-1.2-invariants-or-later|GNU Free Documentation License v1.2 or later - invariants||3.10-
GFDL-1.2-no-invariants-only|GNU Free Documentation License v1.2 only - no invariants||3.10-
GFDL-1.2-no-invariants-or-later|GNU Free Documentation License v1.2 or later - no invariants||3.10-
GFDL-1.2-only|GNU Free Documentation License v1.2 only|f
GFDL-1.2-or-later|GNU Free Documentation License v1.2 or later|f
GFDL-1.3-invariants-only|GNU Free Documentation License v1.3 only - invariants||3.10-
GFDL-1.3-invariants-or-later|GNU Free Documentation License v1.3 or later - invariants||3.10-
GFDL-1.3-no-invariants-only|GNU Free Documentation License v1.3 only - no invariants||3.10-
GFDL-1.3-no-invariants-or-later|GNU Free Documentation License v1.3 or later - no invariants||3.10-
GFDL-1.3-only|GNU Free Documentation License v1.3 only|f
GFDL-1.3-or-later|GNU Free Documentation License v1.3 or later|f
Giftware|Giftware License
GL2PS|GL2PS License
Glide|3dfx Glide License
Glulxe|Glulxe License
GLWTPL|Good Luck With That Public License||3.10-
gnuplot|gnuplot License|f
GPL-1.0-only|GNU General Public License v1.0 only
GPL-1.0-or-later|GNU General Public License v1.0 or later
GPL-2.0-only|GNU General Public License v2.0 only|of
GPL-2.0-or-later|GNU General Public License v2.0 or later|of
GPL-3.0-only|GNU General Public License v3.0 only|of
GPL-3.0-or-later|GNU General Public License v3.0 or later|of
Graphics-Gems|Graphics Gems License||3.23-
gSOAP-1.3b|gSOAP Public License v1.3b
gtkbook|gtkbook License||3.23-
Gutmann|Gutmann License||3.25-
HaskellReport|Haskell Language Report License
HDF5|HDF5 License||3.26-
hdparm|hdparm License||3.23-
HIDAPI|HIDAPI License||3.25-
Hippocratic-2.1|Hippocratic License 2.1||3.9-
HP-1986|Hewlett-Packard 1986 License||3.23-
HP-1989|Hewlett-Packard 1989 License||3.23-
HPND-DEC|Historical Permission Notice and Disclaimer - DEC variant||3.23-
HPND-doc-sell|Historical Permission Notice and Disclaimer - documentation sell variant||3.23-
HPND-doc|Historical Permission Notice and Disclaimer - documentation variant||3.23-
HPND-export-US-acknowledgement|HPND with US Government export control warning and acknowledgment||3.25-
HPND-export-US-modify|HPND with US Government export control warning and modification rqmt||3.23-
HPND-export-US|HPND with US Government export control warning||3.23-
HPND-export2-US|HPND with US Government export control and 2 disclaimers||3.25-
HPND-Fenneberg-Livingston|Historical Permission Notice and Disclaimer - Fenneberg-Livingston variant||3.23-
HPND-INRIA-IMAG|Historical Permission Notice and Disclaimer    - INRIA-IMAG variant||3.23-
HPND-Intel|Historical Permission Notice and Disclaimer - Intel variant||3.25-
HPND-Kevlin-Henney|Historical Permission Notice and Disclaimer - Kevlin Henney variant||3.23-
HPND-Markus-Kuhn|Historical Permission Notice and Disclaimer - Markus Kuhn variant||3.23-
HPND-merchantability-variant|Historical Permission Notice and Disclaimer - merchantability variant||3.25-
HPND-MIT-disclaimer|Historical Permission Notice and Disclaimer with MIT disclaimer||3.23-
HPND-Netrek|Historical Permission Notice and Disclaimer - Netrek variant||3.25-
HPND-Pbmplus|Historical Permission Notice and Disclaimer - Pbmplus variant||3.23-
HPND-sell-MIT-disclaimer-xserver|Historical Permission Notice and Disclaimer - sell xserver variant with MIT disclaimer||3.23-
HPND-sell-regexpr|Historical Permission Notice and Disclaimer - sell regexpr variant||3.23-
HPND-sell-variant-critical-systems|HPND - sell variant with safety critical systems clause||3.28-
HPND-sell-variant-MIT-disclaimer-rev|HPND sell variant with MIT disclaimer - reverse||3.25-
HPND-sell-variant-MIT-disclaimer|HPND sell variant with MIT disclaimer||3.23-
HPND-sell-variant|Historical Permission Notice and Disclaimer - sell variant||3.6-
HPND-SMC|Historical Permission Notice and Disclaimer - SMC variant||3.28-
HPND-UC-export-US|Historical Permission Notice and Disclaimer - University of California, US export warning||3.25-
HPND-UC|Historical Permission Notice and Disclaimer - University of California variant||3.23-
HPND|Historical Permission Notice and Disclaimer|of
HTMLTIDY|HTML Tidy License||3.16-
hyphen-bulgarian|hyphen-bulgarian License||3.28-
IBM-pibs|IBM PowerPC Initialization and Boot Software
ICU|ICU License|o
IEC-Code-Components-EULA|IEC    Code Components End-user licence agreement||3.23-
IJG-short|Independent JPEG Group License - short||3.23-
IJG|Independent JPEG Group License|f
ImageMagick|ImageMagick License
iMatix|iMatix Standard Function Library Agreement|f
Imlib2|Imlib2 License|f
Info-ZIP|Info-ZIP License
Inner-Net-2.0|Inner Net License v2.0||3.23-
InnoSetup|Inno Setup License||3.26-
Intel-ACPI|Intel ACPI Software License Agreement
Intel|Intel Open Source License|of
Interbase-1.0|Interbase Public License v1.0
IPA|IPA Font License|of
IPL-1.0|IBM Public License v1.0|of
ISC-Veillard|ISC Veillard variant||3.23-
ISC|ISC License|of
ISO-permission|ISO permission notice||3.28-
Jam|Jam License|o|3.16-
JasPer-2.0|JasPer License
jove|Jove License||3.26-
JPL-image|JPL Image Use Policy||3.23-
JPNIC|Japan Network Information Center License||3.6-
JSON|JSON License
Kastrup|Kastrup License||3.23-
Kazlib|Kazlib License||3.23-
Knuth-CTAN|Knuth CTAN License||3.23-
LAL-1.2|Licence Art Libre 1.2
LAL-1.3|Licence Art Libre 1.3
Latex2e-translated-notice|Latex2e with translated notice permission||3.23-
Latex2e|Latex2e License
Leptonica|Leptonica License
LGPL-2.0-only|GNU Library General Public License v2 only|o
LGPL-2.0-or-later|GNU Library General Public License v2 or later|o
LGPL-2.1-only|GNU Lesser General Public License v2.1 only|of
LGPL-2.1-or-later|GNU Lesser General Public License v2.1 or later|of
LGPL-3.0-only|GNU Lesser General Public License v3.0 only|of
LGPL-3.0-or-later|GNU Lesser General Public License v3.0 or later|of
LGPLLR|Lesser General Public License For Linguistic Resources
libpng-1.6.35|PNG Reference Library License v1 (for libpng 0.5 through 1.6.35)||3.26-
libpng-2.0|PNG Reference Library version 2||3.6-
Libpng|libpng License
libselinux-1.0|libselinux public domain notice||3.9-
libtiff|libtiff License
libutil-David-Nugent|libutil David Nugent License||3.23-
LiLiQ-P-1.1|Licence Libre du Québec – Permissive version 1.1|o
LiLiQ-R-1.1|Licence Libre du Québec – Réciprocité version 1.1|o
LiLiQ-Rplus-1.1|Licence Libre du Québec – Réciprocité forte version 1.1|o
Linux-man-pages-1-para|Linux man-pages - 1 paragraph||3.23-
Linux-man-pages-copyleft-2-para|Linux man-pages Copyleft - 2 paragraphs||3.23-
Linux-man-pages-copyleft-var|Linux man-pages Copyleft Variant||3.23-
Linux-man-pages-copyleft|Linux man-pages Copyleft||3.16-
Linux-OpenIB|Linux Kernel Variant of OpenIB.org license||3.2-
LOOP|Common Lisp LOOP License||3.23-
LPD-document|LPD Documentation License||3.23-
LPL-1.02|Lucent Public License v1.02|of
LPL-1.0|Lucent Public License Version 1.0|o
LPPL-1.0|LaTeX Project Public License v1.0
LPPL-1.1|LaTeX Project Public License v1.1
LPPL-1.2|LaTeX Project Public License v1.2|f
LPPL-1.3a|LaTeX Project Public License v1.3a|f
LPPL-1.3c|LaTeX Project Public License v1.3c|o
lsof|lsof License||3.23-
Lucida-Bitmap-Fonts|Lucida Bitmap Fonts License||3.23-
LZMA-SDK-9.11-to-9.20|LZMA SDK License (versions 9.11 to 9.20)||3.23-
LZMA-SDK-9.22|LZMA SDK License (versions 9.22 and beyond)||3.23-
Mackerras-3-Clause-acknowledgment|Mackerras 3-Clause - acknowledgment variant||3.23-
Mackerras-3-Clause|Mackerras 3-Clause License||3.23-
magaz|magaz License||3.23-
mailprio|mailprio License||3.23-
MakeIndex|MakeIndex License
man2html|man2html License||3.26-
Martin-Birgmeier|Martin Birgmeier License||3.23-
McPhee-slideshow|McPhee Slideshow License||3.23-
metamail|metamail License||3.23-
Minpack|Minpack License||3.23-
MIPS|MIPS License||3.26-
MirOS|The MirOS Licence|o
MIT-0|MIT No Attribution|o|3.2-
MIT-advertising|Enlightenment License (e16)
MIT-Click|MIT Click License||3.26-
MIT-CMU|CMU License
MIT-enna|enna License
MIT-feh|feh License
MIT-Festival|MIT Festival Variant||3.23-
MIT-Khronos-old|MIT Khronos - old variant||3.25-
MIT-Modern-Variant|MIT License Modern Variant|o|3.16-
MIT-open-group|MIT Open Group variant||3.16-
MIT-STK|MIT-STK License||3.28-
MIT-testregex|MIT testregex Variant||3.23-
MIT-Wu|MIT Tom Wu Variant||3.23-
MITNFA|MIT +no-false-attribs license
MIT|MIT License|of
MMIXware|MMIXware License||3.23-
MMPL-1.0.1|Minecraft Mod Public License v1.0.1||3.28-
Motosoto|Motosoto License|o
MPEG-SSG|MPEG Software Simulation||3.23-
mpi-permissive|mpi Permissive License||3.23-
mpich2|mpich2 License
MPL-1.0|Mozilla Public License 1.0|o
MPL-1.1|Mozilla Public License 1.1|of
MPL-2.0-no-copyleft-exception|Mozilla Public License 2.0 (no copyleft exception)|o
MPL-2.0|Mozilla Public License 2.0|of
mplus|mplus Font License||3.23-
MS-LPL|Microsoft Limited Public License||3.23-
MS-PL|Microsoft Public License|of
MS-RL|Microsoft Reciprocal License|of
MTLL|Matrix Template Library License
MulanPSL-1.0|Mulan Permissive Software License, Version 1||3.9-
MulanPSL-2.0|Mulan Permissive Software License, Version 2|o|3.9-
Multics|Multics License|o
Mup|Mup License
NAIST-2003|Nara Institute of Science and Technology License (2003)||3.16-
NASA-1.3|NASA Open Source Agreement 1.3|o
Naumen|Naumen Public License|o
NBPL-1.0|Net Boolean Public License v1
NCBI-PD|NCBI Public Domain Notice||3.25-
NCGL-UK-2.0|Non-Commercial Government Licence||3.9-
NCL|NCL Source Code License||3.25-
NCSA|University of Illinois/NCSA Open Source License|of
Net-SNMP|Net-SNMP License||3.0-3.23
NetCDF|NetCDF license
Newsletr|Newsletr License
NGPL|Nethack General Public License|o
ngrep|ngrep License||3.26-
NICTA-1.0|NICTA Public Software License, Version 1.0||3.23-
NIST-PD-fallback|NIST Public Domain Notice with license fallback||3.10-
NIST-PD-TNT|NIST    Public Domain Notice TNT variant||3.28-
NIST-PD|NIST Public Domain Notice||3.10-
NIST-Software|NIST Software License||3.23-
NLOD-1.0|Norwegian Licence for Open Government Data (NLOD) 1.0
NLOD-2.0|Norwegian Licence for Open Government Data (NLOD) 2.0||3.16-
NLPL|No Limit Public License
Nokia|Nokia Open Source License|of
NOSL|Netizen Open Source License|f
Noweb|Noweb License
NPL-1.0|Netscape Public License v1.0|f
NPL-1.1|Netscape Public License v1.1|f
NPOSL-3.0|Non-Profit Open Software License 3.0|o
NRL|NRL License
NTIA-PD|NTIA Public Domain Notice||3.26-
NTP-0|NTP No Attribution||3.9-
NTP|NTP License|o
O-UDA-1.0|Open Use of Data Agreement v1.0||3.9-
OAR|OAR License||3.25-
OCCT-PL|Open CASCADE Technology Public License
OCLC-2.0|OCLC Research Public License 2.0|o
ODbL-1.0|Open Data Commons Open Database License v1.0|f
ODC-By-1.0|Open Data Commons Attribution License v1.0||3.2-
OFFIS|OFFIS License||3.23-
OFL-1.0-no-RFN|SIL Open Font License 1.0 with no Reserved Font Name||3.9-
OFL-1.0-RFN|SIL Open Font License 1.0 with Reserved Font Name||3.9-
OFL-1.0|SIL Open Font License 1.0|f
OFL-1.1-no-RFN|SIL Open Font License 1.1 with no Reserved Font Name|o|3.9-
OFL-1.1-RFN|SIL Open Font License 1.1 with Reserved Font Name|o|3.9-
OFL-1.1|SIL Open Font License 1.1|of
OGC-1.0|OGC Software License, Version 1.0||3.9-
OGDL-Taiwan-1.0|Taiwan Open Government Data License, version 1.0||3.16-
OGL-Canada-2.0|Open Government Licence - Canada||3.9-
OGL-UK-1.0|Open Government Licence v1.0||3.6-
OGL-UK-2.0|Open Government Licence v2.0||3.6-
OGL-UK-3.0|Open Government Licence v3.0||3.6-
OGTSL|Open Group Test Suite License|o
OLDAP-1.1|Open LDAP Public License v1.1
OLDAP-1.2|Open LDAP Public License v1.2
OLDAP-1.3|Open LDAP Public License v1.3
OLDAP-1.4|Open LDAP Public License v1.4
OLDAP-2.0.1|Open LDAP Public License v2.0.1
OLDAP-2.0|Open LDAP Public License v2.0 (or possibly 2.0A and 2.0B)
OLDAP-2.1|Open LDAP Public License v2.1
OLDAP-2.2.1|Open LDAP Public License v2.2.1
OLDAP-2.2.2|Open LDAP Public License 2.2.2
OLDAP-2.2|Open LDAP Public License v2.2
OLDAP-2.3|Open LDAP Public License v2.3|f
OLDAP-2.4|Open LDAP Public License v2.4
OLDAP-2.5|Open LDAP Public License v2.5
OLDAP-2.6|Open LDAP Public License v2.6
OLDAP-2.7|Open LDAP Public License v2.7|f
OLDAP-2.8|Open LDAP Public License v2.8|o
OLFL-1.3|Open Logistics Foundation License Version 1.3|o|3.23-
OML|Open Market License
OpenMDW-1.0|OpenMDW License Agreement v1.0||3.28-
OpenPBS-2.3|OpenPBS v2.3 Software License||3.23-
OpenSSL-standalone|OpenSSL License - standalone||3.23-
OpenSSL|OpenSSL License|f
OpenVision|OpenVision License||3.23-
OPL-1.0|Open Public License v1.0
OPL-UK-3.0|United    Kingdom Open Parliament Licence v3.0||3.23-
OPUBL-1.0|Open Publication License v1.0||3.16-
OSC-1.0|OSC License 1.0|o|3.28-
OSET-PL-2.1|OSET Public License version 2.1|o
OSL-1.0|Open Software License 1.0|of
OSL-1.1|Open Software License 1.1|f
OSL-2.0|Open Software License 2.0|of
OSL-2.1|Open Software License 2.1|of
OSL-3.0|Open Software License 3.0|of
OSSP|OSSP License||3.28-
PADL|PADL License||3.23-
ParaType-Free-Font-1.3|ParaType Free Font Licensing Agreement v1.3||3.28-
Parity-6.0.0|The Parity Public License 6.0.0||3.6-
Parity-7.0.0|The Parity Public License 7.0.0||3.9-
PDDL-1.0|Open Data Commons Public Domain Dedication & License 1.0
PHP-3.01|PHP License v3.01|of
PHP-3.0|PHP License v3.0|o
Pixar|Pixar License||3.23-
pkgconf|pkgconf License||3.25-
Plexus|Plexus Classworlds License
pnmstitch|pnmstitch License||3.23-
PolyForm-Noncommercial-1.0.0|PolyForm Noncommercial License 1.0.0||3.9-
PolyForm-Small-Business-1.0.0|PolyForm Small Business License 1.0.0||3.9-
PostgreSQL|PostgreSQL License|o
PPL|Peer Production License||3.25-
PSF-2.0|Python Software Foundation License 2.0||3.9-
psfrag|psfrag License
psutils|psutils License
Python-2.0.1|Python License 2.0.1||3.23-
Python-2.0|Python License 2.0|of
python-ldap|Python ldap License||3.23-
Qhull|Qhull License
QPL-1.0-INRIA-2004|Q Public License 1.0 - INRIA 2004 variant||3.23-
QPL-1.0|Q Public License 1.0|of
radvd|radvd License||3.23-
Rdisc|Rdisc License
RHeCos-1.1|Red Hat eCos Public License v1.1
RPL-1.1|Reciprocal Public License 1.1|o
RPL-1.5|Reciprocal Public License 1.5|o
RPSL-1.0|RealNetworks Public Source License v1.0|of
RSA-MD|RSA Message-Digest License
RSCPL|Ricoh Source Code Public License|o
Ruby-pty|Ruby pty extension license||3.25-
Ruby|Ruby License|f
SAX-PD-2.0|Sax Public Domain Notice 2.0||3.23-
SAX-PD|Sax Public Domain Notice
Saxpath|Saxpath License
SCEA|SCEA Shared Source License
SchemeReport|Scheme Language Report License||3.16-
Sendmail-8.23|Sendmail License 8.23||3.6-
Sendmail-Open-Source-1.1|Sendmail Open Source License v1.1||3.26-
Sendmail|Sendmail License
SGI-B-1.0|SGI Free Software License B v1.0
SGI-B-1.1|SGI Free Software License B v1.1
SGI-B-2.0|SGI Free Software License B v2.0|f
SGI-OpenGL|SGI OpenGL License||3.23-
SGMLUG-PM|SGMLUG Parser Materials License||3.28-
SGP4|SGP4 Permission Notice||3.23-
SHL-0.51|Solderpad Hardware License, Version 0.51||3.6-
SHL-0.5|Solderpad Hardware License v0.5||3.6-
SimPL-2.0|Simple Public License 2.0|o
SISSL-1.2|Sun Industry Standards Source License v1.2
SISSL|Sun Industry Standards Source License v1.1|of
Sleepycat|Sleepycat License|of
SL|SL License||3.23-
SMAIL-GPL|SMAIL General Public License||3.26-
SMLNJ|Standard ML of New Jersey License|f
SMPPL|Secure Messaging Protocol Public License
SNIA|SNIA Public License 1.1
snprintf|snprintf License||3.23-
SOFA|SOFA Software License||3.26-
softSurfer|softSurfer License||3.23-
Soundex|Soundex License||3.23-
Spencer-86|Spencer License 86
Spencer-94|Spencer License 94
Spencer-99|Spencer License 99
SPL-1.0|Sun Public License v1.0|of
ssh-keyscan|ssh-keyscan License||3.23-
SSH-OpenSSH|SSH OpenSSH license||3.9-
SSH-short|SSH short notice||3.9-
SSLeay-standalone|SSLeay License - standalone||3.23-
SSPL-1.0|Server Side Public License, v 1||3.6-
SugarCRM-1.1.3|SugarCRM Public License v1.1.3
SUL-1.0|Sustainable Use License v1.0||3.28-
Sun-PPP-2000|Sun PPP License (2000)||3.25-
Sun-PPP|Sun PPP License||3.23-
SunPro|SunPro License||3.23-
SWL|Scheme Widget Library (SWL) Software License Agreement
swrule|swrule License||3.23-
Symlinks|Symlinks License||3.23-
TAPR-OHL-1.0|TAPR Open Hardware License v1.0||3.6-
TCL|TCL/TK License
TCP-wrappers|TCP Wrappers License
TekHVC|TekHVC License||3.28-
TermReadKey|TermReadKey License||3.23-
TGPPL-1.0|Transitive Grace Period Public Licence 1.0||3.23-
ThirdEye|ThirdEye License||3.26-
threeparttable|threeparttable License||3.25-
TMate|TMate Open Source License
TORQUE-1.1|TORQUE v2.5+ Software License v1.1
TOSL|Trusster Open Source License
TPDL|Time::ParseDate License||3.23-
TPL-1.0|THOR Public License 1.0||3.23-
TrustedQSL|TrustedQSL License||3.26-
TTWL|Text-Tabs+Wrap License||3.23-
TTYP0|TTYP0 License||3.23-
TU-Berlin-1.0|Technische Universitaet Berlin License 1.0||3.2-
TU-Berlin-2.0|Technische Universitaet Berlin License 2.0||3.2-
Ubuntu-font-1.0|Ubuntu Font Licence v1.0||3.25-
UCAR|UCAR License||3.23-
UCL-1.0|Upstream Compatibility License v1.0|o|3.9-
ulem|ulem License||3.23-
UMich-Merit|Michigan/Merit Networks License||3.23-
Unicode-3.0|Unicode License v3|o|3.23-
Unicode-DFS-2015|Unicode License Agreement - Data Files and Software (2015)
Unicode-DFS-2016|Unicode License Agreement - Data Files and Software (2016)|o
Unicode-TOU|Unicode Terms of Use
UnixCrypt|UnixCrypt License||3.23-
Unlicense-libtelnet|Unlicense - libtelnet variant||3.26-
Unlicense-libwhirlpool|Unlicense - libwhirlpool variant||3.26-
Unlicense|The Unlicense|of
UnRAR|UnRAR License||3.28-
UPL-1.0|Universal Permissive License v1.0|of
URT-RLE|Utah Raster Toolkit Run Length Encoded License||3.23-
Vim|Vim License|f
Vixie-Cron|Vixie Cron License||3.28-
VOSTROM|VOSTROM Public License for Open Source
VSL-1.0|Vovida Software License v1.0|o
W3C-19980720|W3C Software Notice and License (1998-07-20)
W3C-20150513|W3C Software Notice and Document License (2015-05-13)|o
W3C|W3C Software Notice and License (2002-12-31)|of
w3m|w3m License||3.23-
Watcom-1.0|Sybase Open Watcom Public License 1.0|o
Widget-Workshop|Widget Workshop License||3.23-
WordNet|WordNet License|o|3.28-
Wsuipa|Wsuipa License
WTFNMFPL|Do What The F*ck You Want To But It's Not My Fault Public License||3.28-
WTFPL|Do What The F*ck You Want To Public License|f
wwl|WWL License||3.26-
X11-distribute-modifications-variant|X11 License Distribution Modification Variant||3.16-
X11-no-permit-persons|X11 no permit persons clause||3.28-
X11-swapped|X11 swapped final paragraphs||3.25-
X11|X11 License|f
Xdebug-1.03|Xdebug License v 1.03||3.23-
Xerox|Xerox License
Xfig|Xfig License||3.23-
XFree86-1.1|XFree86 License 1.1|f
xinetd|xinetd License|f
xkeyboard-config-Zinoviev|xkeyboard-config Zinoviev License||3.23-
xlock|xlock License||3.23-
Xnet|X.Net License|o
xpp|XPP License
XSkat|XSkat License
xzoom|xzoom License||3.25-
YPL-1.0|Yahoo! Public License v1.0
YPL-1.1|Yahoo! Public License v1.1|f
Zed|Zed License
Zeeff|Zeeff License||3.23-
Zend-2.0|Zend License v2.0|f
Zimbra-1.3|Zimbra Public License v1.3|f
Zimbra-1.4|Zimbra Public License v1.4
zlib-acknowledgement|zlib/libpng License with Acknowledgement
Zlib|zlib License|of
ZPL-1.1|Zope Public License 1.1
ZPL-2.0|Zope Public License 2.0|of
ZPL-2.1|Zope Public License 2.1|of
""")  #868 (line in Coconut source)


__all__ = [  #871 (line in Coconut source)
    "LicenseId",  #872 (line in Coconut source)
    "mkLicenseId",  #873 (line in Coconut source)
    "licenseIdNamed",  #874 (line in Coconut source)
    "licenseIdList",  #875 (line in Coconut source)
    "licenseName",  #876 (line in Coconut source)
    "licenseIsOsiApproved",  #877 (line in Coconut source)
    "licenseIsFsfLibre",  #878 (line in Coconut source)
    "licenseIdMigrationMessage"]  #879 (line in Coconut source)
