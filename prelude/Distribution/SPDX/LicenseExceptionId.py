#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfb264771

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/SPDX/LicenseExceptionId.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.SPDX.LicenseExceptionId: SPDX's identifiers of exceptions to
licenses, such as Classpath-exception-2.0.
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



from prelude.Distribution.Parsec import ParsecParser  #6 (line in Coconut source)
from prelude.Distribution.Parsec import askCabalSpecVersion  #6 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #6 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseId import _entries  #11 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseId import _listed  #11 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseListVersion import LicenseListVersion  #12 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseListVersion import cabalSpecVersionToSPDXListVersion  #12 (line in Coconut source)
from prelude.Text.Parsec import _matching  #16 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #16 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #17 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #17 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.deriving import Ord  #19 (line in Coconut source)
from prelude.base.deriving import Read  #19 (line in Coconut source)
from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)


@deriving(Ord, Read)  #23 (line in Coconut source)
class LicenseExceptionId(_coconut.NamedTuple("LicenseExceptionId", [("licenseExceptionId", 'str')])):  #24 (line in Coconut source)
    """
    data LicenseExceptionId = DS389_exception | ...
        deriving (Eq, Ord, Show, Read)
    -- each by its identifier; mkLicenseExceptionId says if there is one
    """  #29 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('licenseExceptionId',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        licenseExceptionId: str  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (licenseExceptionId,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    @_coconut_tco  #31 (line in Coconut source)
    def __pretty__(self) -> Doc:  #31 (line in Coconut source)
        return _coconut_tail_call_of(text)(self.licenseExceptionId)  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __parsec__() -> ParsecParser[LicenseExceptionId]:  #34 (line in Coconut source)
        return _coconut_tail_call_of((bind))(askCabalSpecVersion,  #35 (line in Coconut source)
            (lambda version: (bind)(_matching(r"[A-Za-z0-9.-]+"),  #36 (line in Coconut source)
                (lambda name: _named(cabalSpecVersionToSPDXListVersion(version), name)))))  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('licenseExceptionId',))  #35 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def _named(version: LicenseListVersion, name_: str) -> ParsecParser[LicenseExceptionId]:  #42 (line in Coconut source)
    _coconut_case_match_to_0 = mkLicenseExceptionId(version, name_)  #43 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #44 (line in Coconut source)
        _coconut_match_set_name_exception = _coconut.unmatched  #44 (line in Coconut source)
        exception = _coconut.unmatched  #44 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #44 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #44 (line in Coconut source)
            _coconut_match_set_name_exception = _coconut_match_temp_0[0]  #44 (line in Coconut source)
            _coconut_case_match_check_0 = True  #44 (line in Coconut source)
    if _coconut_case_match_check_0:  #44 (line in Coconut source)
        exception = _coconut_match_set_name_exception  #44 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #44 (line in Coconut source)
        return _coconut_tail_call_of(pure)(exception)  #44 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #45 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #45 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #45 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #45 (line in Coconut source)
                _coconut_case_match_check_0 = True  #45 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #45 (line in Coconut source)
            return _coconut_tail_call_of(unexpected)(f"Unknown SPDX license exception identifier: {name_}")  #46 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #43 (line in Coconut source)
                _coconut.match_already_handled()  #43 (line in Coconut source)
            else:  #43 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #43 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #43 (line in Coconut source)

    raise _coconut_MatchError('match mkLicenseExceptionId(version, name_):', _coconut_case_match_to_0)  #43 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #42 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def mkLicenseExceptionId(  #50 (line in Coconut source)
    version: LicenseListVersion,  #51 (line in Coconut source)
    name_: str  #52 (line in Coconut source)
    ) -> Maybe[LicenseExceptionId]:  #53 (line in Coconut source)
    """
    mkLicenseExceptionId :: LicenseListVersion -> String -> Maybe LicenseExceptionId
    """  #56 (line in Coconut source)
    if _listed(_EXCEPTIONS, version, name_):  #57 (line in Coconut source)
        return _coconut_tail_call_of(Just)(LicenseExceptionId(name_))  #57 (line in Coconut source)
    return nothing  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLicenseExceptionId)  #50 (line in Coconut source)


def licenseExceptionIdList(version: LicenseListVersion) -> _coconut.typing.Sequence[LicenseExceptionId]:  #60 (line in Coconut source)
    """
    licenseExceptionIdList :: LicenseListVersion -> [LicenseExceptionId]
    """  #63 (line in Coconut source)
    return [  #64 (line in Coconut source)
        LicenseExceptionId(name_)  #65 (line in Coconut source)
        for name_ in _EXCEPTIONS  #66 (line in Coconut source)
        if _listed(_EXCEPTIONS, version, name_)]  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(licenseExceptionIdList)  #60 (line in Coconut source)


def licenseExceptionName(exception: LicenseExceptionId) -> str:  #71 (line in Coconut source)
    """
    licenseExceptionName :: LicenseExceptionId -> String
    """  #74 (line in Coconut source)
    return _EXCEPTIONS[exception.licenseExceptionId].name  #75 (line in Coconut source)


#: each exception's identifier and name, and the versions of the list that it's
#: in, if it isn't in all of them
if not TYPE_CHECKING: _coconut_lazy_annotate_def(licenseExceptionName)  #71 (line in Coconut source)


_EXCEPTIONS = _entries("""
389-exception|389 Directory Server Exception
Asterisk-exception|Asterisk exception||3.23-
Asterisk-linking-protocols-exception|Asterisk linking protocols exception||3.25-
Autoconf-exception-2.0|Autoconf exception 2.0
Autoconf-exception-3.0|Autoconf exception 3.0
Autoconf-exception-generic-3.0|Autoconf generic exception for GPL-3.0||3.23-
Autoconf-exception-generic|Autoconf generic exception||3.23-
Autoconf-exception-macro|Autoconf macro exception||3.23-
Bison-exception-1.24|Bison exception 1.24||3.23-
Bison-exception-2.2|Bison exception 2.2
Bootloader-exception|Bootloader Distribution Exception
CGAL-linking-exception|CGAL Linking Exception||3.26-
Classpath-exception-2.0-short|Classpath exception 2.0 - short||3.28-
Classpath-exception-2.0|Classpath exception 2.0
CLISP-exception-2.0|CLISP exception 2.0
cryptsetup-OpenSSL-exception|cryptsetup OpenSSL exception||3.23-
Digia-Qt-LGPL-exception-1.1|Digia Qt LGPL Exception version 1.1||3.26-
DigiRule-FOSS-exception|DigiRule FOSS License Exception
eCos-exception-2.0|eCos exception 2.0
erlang-otp-linking-exception|Erlang/OTP Linking Exception||3.25-
Fawkes-Runtime-exception|Fawkes Runtime Exception
FLTK-exception|FLTK exception
fmt-exception|fmt exception||3.23-
Font-exception-2.0|Font exception 2.0
freertos-exception-2.0|FreeRTOS Exception 2.0
GCC-exception-2.0-note|GCC    Runtime Library exception 2.0 - note variant||3.23-
GCC-exception-2.0|GCC Runtime Library exception 2.0
GCC-exception-3.1|GCC Runtime Library exception 3.1
Gmsh-exception|Gmsh exception||3.23-
GNAT-exception|GNAT exception||3.23-
GNOME-examples-exception|GNOME examples exception||3.23-
GNU-compiler-exception|GNU Compiler Exception||3.23-
gnu-javamail-exception|GNU JavaMail exception
GPL-3.0-389-ds-base-exception|GPL-3.0 389 DS Base Exception||3.26-
GPL-3.0-interface-exception|GPL-3.0 Interface Exception||3.23-
GPL-3.0-linking-exception|GPL-3.0 Linking Exception||3.9-
GPL-3.0-linking-source-exception|GPL-3.0 Linking Exception (with Corresponding Source)||3.9-
GPL-CC-1.0|GPL Cooperation Commitment 1.0||3.6-
GStreamer-exception-2005|GStreamer Exception (2005)||3.23-
GStreamer-exception-2008|GStreamer Exception (2008)||3.23-
harbour-exception|harbour exception||3.26-
i2p-gpl-java-exception|i2p GPL+Java Exception
Independent-modules-exception|Independent Module Linking exception||3.26-
KiCad-libraries-exception|KiCad Libraries Exception||3.23-
kvirc-openssl-exception|kvirc OpenSSL Exception||3.28-
LGPL-3.0-linking-exception|LGPL-3.0 Linking Exception||3.9-
libpri-OpenH323-exception|libpri OpenH323 exception||3.23-
Libtool-exception|Libtool Exception
Linux-syscall-note|Linux Syscall Note
LLGPL|LLGPL Preamble||3.23-
LLVM-exception|LLVM Exception||3.2-
LZMA-exception|LZMA exception
mif-exception|Macros and Inline Functions Exception
Nokia-Qt-exception-1.1|Nokia Qt LGPL exception 1.1||3.0-3.2
mxml-exception|mxml Exception||3.26-
OCaml-LGPL-linking-exception|OCaml LGPL Linking Exception||3.6-
OCCT-exception-1.0|Open CASCADE Exception 1.0
OpenJDK-assembly-exception-1.0|OpenJDK Assembly exception 1.0||3.2-
openvpn-openssl-exception|OpenVPN OpenSSL Exception
PCRE2-exception|PCRE2 exception||3.25-
polyparse-exception|Polyparse Exception||3.26-
PS-or-PDF-font-exception-20170817|PS/PDF font exception (2017-08-17)||3.2-
QPL-1.0-INRIA-2004-exception|INRIA QPL 1.0 2004 variant exception||3.23-
Qt-GPL-exception-1.0|Qt GPL exception 1.0||3.2-
Qt-LGPL-exception-1.1|Qt LGPL exception 1.1||3.2-
Qwt-exception-1.0|Qwt exception 1.0
romic-exception|Romic Exception||3.25-
RRDtool-FLOSS-exception-2.0|RRDtool FLOSS exception 2.0||3.25-
rsync-linking-exception|rsync Linking Exception||3.28-
SANE-exception|SANE Exception||3.23-
SHL-2.0|Solderpad Hardware License v2.0||3.9-
SHL-2.1|Solderpad Hardware License v2.1||3.9-
Simple-Library-Usage-exception|Simple Library Usage Exception||3.28-
sqlitestudio-OpenSSL-exception|sqlitestudio OpenSSL exception||3.28-
stunnel-exception|stunnel Exception||3.23-
SWI-exception|SWI exception||3.23-
Swift-exception|Swift Exception||3.6-
Texinfo-exception|Texinfo exception||3.23-
u-boot-exception-2.0|U-Boot exception 2.0
UBDL-exception|Unmodified Binary Distribution exception||3.23-
Universal-FOSS-exception-1.0|Universal FOSS Exception, Version 1.0||3.6-
vsftpd-openssl-exception|vsftpd OpenSSL exception||3.23-
WxWindows-exception-3.1|WxWindows Library Exception 3.1
x11vnc-openssl-exception|x11vnc OpenSSL Exception||3.23-
""")  #165 (line in Coconut source)


__all__ = [  #168 (line in Coconut source)
    "LicenseExceptionId",  #169 (line in Coconut source)
    "mkLicenseExceptionId",  #170 (line in Coconut source)
    "licenseExceptionIdList",  #171 (line in Coconut source)
    "licenseExceptionName"]  #172 (line in Coconut source)
