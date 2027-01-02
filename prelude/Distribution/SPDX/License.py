#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb5d8ae7c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/SPDX/License.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.SPDX.License: a package's license, as SPDX writes them.

    simpleParsec(License, "MIT OR Apache-2.0")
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



import re  #7 (line in Coconut source)

from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #9 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #10 (line in Coconut source)
from prelude.Distribution.Parsec import askCabalSpecVersion  #10 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #10 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #10 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #16 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseExceptionId import LicenseExceptionId  #17 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseId import LicenseId  #18 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseId import licenseIdNamed  #18 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseListVersion import cabalSpecVersionToSPDXListVersion  #19 (line in Coconut source)
from prelude.Text.Parsec import between  #22 (line in Coconut source)
from prelude.Text.Parsec import char  #22 (line in Coconut source)
from prelude.Text.Parsec import lazy  #22 (line in Coconut source)
from prelude.Text.Parsec import option  #22 (line in Coconut source)
from prelude.Text.Parsec import optionMaybe  #22 (line in Coconut source)
from prelude.Text.Parsec import skipMany1  #22 (line in Coconut source)
from prelude.Text.Parsec import space  #22 (line in Coconut source)
from prelude.Text.Parsec import spaces  #22 (line in Coconut source)
from prelude.Text.Parsec import string  #22 (line in Coconut source)
from prelude.Text.Parsec import _matching  #22 (line in Coconut source)
from prelude.Text.Parsec import try_ as attempt  #34 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #35 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #35 (line in Coconut source)
from prelude.Text.PrettyPrint import parens  #35 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #35 (line in Coconut source)
from prelude.base.classes import pure  #36 (line in Coconut source)
from prelude.base.deriving import Ord  #37 (line in Coconut source)
from prelude.base.deriving import Read  #37 (line in Coconut source)
from prelude.base.deriving import deriving  #37 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #38 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #38 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #38 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #38 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import Maybe  #39 (line in Coconut source)
from prelude.base.types import Nothing  #39 (line in Coconut source)
from prelude.base.types import maybe  #39 (line in Coconut source)
from prelude.base.types import nothing  #39 (line in Coconut source)


@deriving(Ord, Read)  #42 (line in Coconut source)
class LicenseRef(_coconut.NamedTuple("LicenseRef", [("licenseDocumentRef", 'Maybe[str]'), ("licenseRef", 'str')])):  #43 (line in Coconut source)
    """
    data LicenseRef  -- a license that isn't in SPDX's list
        deriving (Eq, Ord, Show, Read)
    licenseRef :: LicenseRef -> String
    licenseDocumentRef :: LicenseRef -> Maybe String
    """  #49 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('licenseDocumentRef', 'licenseRef')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        licenseDocumentRef: Maybe[str]  #43 (line in Coconut source)
        licenseRef: str  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (licenseDocumentRef, licenseRef,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    __record_syntax__ = True  #51 (line in Coconut source)

    @_coconut_tco  #53 (line in Coconut source)
    def __pretty__(self) -> Doc:  #53 (line in Coconut source)
        return _coconut_tail_call_of(text)(  #53 (line in Coconut source)
            maybe("", lambda document: f"DocumentRef-{document}:", self.licenseDocumentRef)  #54 (line in Coconut source)
            + f"LicenseRef-{self.licenseRef}")  #55 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __parsec__() -> ParsecParser[LicenseRef]:  #59 (line in Coconut source)
        return _coconut_tail_call_of((bind))(  #63 (line in Coconut source)
            option(  #60 (line in Coconut source)
            nothing,  #61 (line in Coconut source)
            ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(string("DocumentRef-"), _idstring), char(":"))).__fmap__(Just)),  #62 (line in Coconut source)
            (lambda document: ((_coconut_op_U2a_U3e)(string("LicenseRef-"), _idstring)).__fmap__(_coconut_partial(  #64 (line in Coconut source)
                LicenseRef, document))))  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('licenseDocumentRef', 'licenseRef'))  #60 (line in Coconut source)

_idstring: ParsecParser[str] = _matching(r"[A-Za-z0-9.-]+")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def mkLicenseRef(document: Maybe[str], name: str) -> Maybe[LicenseRef]:  #73 (line in Coconut source)
    """
    mkLicenseRef :: Maybe String -> String -> Maybe LicenseRef
    -- Nothing, if there's anything but letters, digits, hyphens, and dots
    """  #77 (line in Coconut source)
    if all(  #78 (line in Coconut source)
        (re.fullmatch(r"[A-Za-z0-9.-]*", part) for part in [name, *document])):  #79 (line in Coconut source)
        return _coconut_tail_call_of(Just)(LicenseRef(document, name))  #78 (line in Coconut source)
    return nothing  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLicenseRef)  #73 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def mkLicenseRef_(document: Maybe[str], name: str) -> LicenseRef:  #83 (line in Coconut source)
    """
    mkLicenseRef' :: Maybe String -> String -> LicenseRef
    -- with hyphens for other characters
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(LicenseRef)(document.__fmap__(_hyphens), _hyphens(name))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLicenseRef_)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _hyphens(s: str) -> str:  #91 (line in Coconut source)
    return _coconut_tail_call_of(re.sub)(r"[^A-Za-z0-9.-]", "-", s)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hyphens)  #91 (line in Coconut source)


@deriving(Ord, Read)  #94 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SimpleLicenseExpression'))  #95 (line in Coconut source)
class _coconut_union_SimpleLicenseExpression(_coconut.union_base):  #95 (line in Coconut source)
    """
    data SimpleLicenseExpression = ELicenseId LicenseId | ELicenseIdPlus LicenseId
        | ELicenseRef LicenseRef
        deriving (Eq, Ord, Show, Read)
    """  #100 (line in Coconut source)

    __slots__ = ()  #95 (line in Coconut source)
    if TYPE_CHECKING:  #95 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ELicenseId], _coconut.typing.Type[ELicenseIdPlus], _coconut.typing.Type[ELicenseRef]], ...]]'  #95 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SimpleLicenseExpression]]'  #95 (line in Coconut source)
    else:  #95 (line in Coconut source)
        _coconut_union_variants = ('ELicenseId', 'ELicenseIdPlus', 'ELicenseRef')  #95 (line in Coconut source)

    if TYPE_CHECKING:  #107 (line in Coconut source)
        @_coconut_tco  #107 (line in Coconut source)
        def __pretty__(self: SimpleLicenseExpression) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #107 (line in Coconut source)
                if _coconut.isinstance(self, ELicenseId) or _coconut.isinstance(self, ELicenseIdPlus) or _coconut.isinstance(self, ELicenseRef):  #107 (line in Coconut source)
                    pass  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #107 (line in Coconut source)
            if _coconut.isinstance(self, ELicenseId):  #109 (line in Coconut source)
                _coconut_case_name__0 = self.name_  #109 (line in Coconut source)
                return pretty(_coconut_case_name__0)  #109 (line in Coconut source)
            if _coconut.isinstance(self, ELicenseIdPlus):  #110 (line in Coconut source)
                _coconut_case_name__1 = self.name_  #110 (line in Coconut source)
                return (_coconut_op_U3c_U3e)(pretty(_coconut_case_name__1), text("+"))  #110 (line in Coconut source)
            if _coconut.isinstance(self, ELicenseRef):  #111 (line in Coconut source)
                ref = self.ref  #111 (line in Coconut source)
                return pretty(ref)  #111 (line in Coconut source)

            raise _coconut.NotImplementedError  #107 (line in Coconut source)
    else:  #107 (line in Coconut source)
        @_coconut_tco  #107 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Doc'}, classdict=_coconut.locals())  #107 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #107 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #107 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
            if not _coconut_match_check_0:  #109 (line in Coconut source)
                if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ELicenseId):  #109 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, ELicenseId, 'ELicenseId', 1)  #109 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #109 (line in Coconut source)
                            _coconut_match_set_name_name_ = _coconut_match_temp_1[0]  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    name_ = _coconut_match_set_name_name_  #109 (line in Coconut source)

                    return _coconut_tail_call_of(pretty)(name_)  #109 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ELicenseIdPlus):  #110 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, ELicenseIdPlus, 'ELicenseIdPlus', 1)  #110 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #110 (line in Coconut source)
                            _coconut_match_set_name_name_ = _coconut_match_temp_3[0]  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)
                    name_ = _coconut_match_set_name_name_  #110 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(pretty(name_), text("+"))  #110 (line in Coconut source)

            if not _coconut_match_check_0:  #111 (line in Coconut source)
                if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, ELicenseRef):  #111 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, ELicenseRef, 'ELicenseRef', 1)  #111 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #111 (line in Coconut source)
                            _coconut_match_set_name_ref = _coconut_match_temp_5[0]  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_match_check_0:  #111 (line in Coconut source)
                    ref = _coconut_match_set_name_ref  #111 (line in Coconut source)

                    return _coconut_tail_call_of(pretty)(ref)  #111 (line in Coconut source)


            if _coconut_match_check_0 is False:  #107 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




    @staticmethod  #113 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def __parsec__() -> ParsecParser[SimpleLicenseExpression]:  #114 (line in Coconut source)
        return _coconut_tail_call_of((bind))(askCabalSpecVersion, (lambda version: (bind)(_idstring, _coconut_partial(_simple, version))))  #115 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #95 (line in Coconut source)
class ELicenseId(_coconut_union_SimpleLicenseExpression, _coconut.NamedTuple("ELicenseId", [("name_", 'LicenseId')]), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('name_',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        name_: LicenseId  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name_,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name_',))  #102 (line in Coconut source)
class ELicenseIdPlus(_coconut_union_SimpleLicenseExpression, _coconut.NamedTuple("ELicenseIdPlus", [("name_", 'LicenseId')]), _coconut.union_variant):  # or any later version  #103 (line in Coconut source)
    __slots__ = ()  # or any later version  #103 (line in Coconut source)
    _coconut_is_data = True  # or any later version  #103 (line in Coconut source)
    __match_args__ = ('name_',)  # or any later version  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # or any later version  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # or any later version  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # or any later version  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # or any later version  #103 (line in Coconut source)
    def __eq__(self, other):  # or any later version  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # or any later version  #103 (line in Coconut source)
    def __hash__(self):  # or any later version  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # or any later version  #103 (line in Coconut source)
    if not TYPE_CHECKING:  # or any later version  #103 (line in Coconut source)
        name_: LicenseId  # or any later version  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # or any later version  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # or any later version  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # or any later version  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # or any later version  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # or any later version  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name_,) = _coconut.data_field_getters(1)  # or any later version  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # or any later version  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name_',))  # or any later version  #103 (line in Coconut source)
class ELicenseRef(_coconut_union_SimpleLicenseExpression, _coconut.NamedTuple("ELicenseRef", [("ref", 'LicenseRef')]), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('ref',)  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        ref: LicenseRef  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #104 (line in Coconut source)

if TYPE_CHECKING:  #95 (line in Coconut source)
    SimpleLicenseExpression: _coconut.typing.TypeAlias = ELicenseId | ELicenseIdPlus | ELicenseRef  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    _coconut_union_SimpleLicenseExpression.__union_variants__ = (ELicenseId, ELicenseIdPlus, ELicenseRef)  #95 (line in Coconut source)
    _coconut_union_SimpleLicenseExpression.__union__ = _coconut_union_SimpleLicenseExpression  #95 (line in Coconut source)
    SimpleLicenseExpression = _coconut_union_SimpleLicenseExpression  #95 (line in Coconut source)

if TYPE_CHECKING:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def _simple(version: CabalSpecVersion, name: str) -> ParsecParser[SimpleLicenseExpression]:  #118 (line in Coconut source)

        _coconut_case_item_0 = name  #120 (line in Coconut source)
        if _coconut.bool():  #120 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #120 (line in Coconut source)
            return pure(ELicenseRef(LicenseRef(nothing, _coconut_case_name_0)))  #120 (line in Coconut source)
        _coconut_case_item_1 = name  #121 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            document = _coconut_sentinel  #121 (line in Coconut source)
            return (((_coconut_op_U2a_U3e)(string(":LicenseRef-"), _idstring)).__fmap__(  #122 (line in Coconut source)
                    lambda name: ELicenseRef(LicenseRef(Just(document), name))))  #123 (line in Coconut source)
        return (  #126 (line in Coconut source)
            (bind)(licenseIdNamed(cabalSpecVersionToSPDXListVersion(version), name),  #127 (line in Coconut source)
                (lambda name_: option(  #128 (line in Coconut source)
                    ELicenseId(name_), char("+").__fmap__(const(ELicenseIdPlus(name_)))))))  #129 (line in Coconut source)


else:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params('0 version, name', {"version": 'CabalSpecVersion', "name": 'str', "return": 'ParsecParser[SimpleLicenseExpression]'})  #118 (line in Coconut source)
    def _simple(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2:  #120 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 11) and (_coconut_match_args[1].startswith("LicenseRef-")):  #120 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1][11:]  #120 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_6  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                name = _coconut_match_set_name_name  #120 (line in Coconut source)

                return _coconut_tail_call_of(pure)(ELicenseRef(LicenseRef(nothing, name)))  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 12) and (_coconut_match_args[1].startswith("DocumentRef-")):  #121 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1][12:]  #121 (line in Coconut source)
                    _coconut_match_set_name_document = _coconut_match_temp_7  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                document = _coconut_match_set_name_document  #121 (line in Coconut source)

                return _coconut_tail_call_of(((_coconut_op_U2a_U3e)(string(":LicenseRef-"), _idstring)).__fmap__)(  #122 (line in Coconut source)
                        lambda name: ELicenseRef(LicenseRef(Just(document), name)))  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("version" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("version")  #126 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #126 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_temp_8  #126 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_9  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                version = _coconut_match_set_name_version  #126 (line in Coconut source)
                name = _coconut_match_set_name_name  #126 (line in Coconut source)

                return _coconut_tail_call_of((bind))(licenseIdNamed(cabalSpecVersionToSPDXListVersion(version), name),  #127 (line in Coconut source)
                        (lambda name_: option(  #128 (line in Coconut source)
                            ELicenseId(name_), char("+").__fmap__(const(ELicenseIdPlus(name_))))))  #129 (line in Coconut source)



        if _coconut_match_check_1 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _simple', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




@deriving(Ord, Read)  #135 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('LicenseExpression'))  #136 (line in Coconut source)
class _coconut_union_LicenseExpression(_coconut.union_base):  #136 (line in Coconut source)
    """
    data LicenseExpression
        = ELicense !SimpleLicenseExpression !(Maybe LicenseExceptionId)
        | EAnd !LicenseExpression !LicenseExpression
        | EOr !LicenseExpression !LicenseExpression
        deriving (Eq, Ord, Show, Read)
    """  #143 (line in Coconut source)

    __slots__ = ()  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ELicense], _coconut.typing.Type[EAnd], _coconut.typing.Type[EOr]], ...]]'  #136 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LicenseExpression]]'  #136 (line in Coconut source)
    else:  #136 (line in Coconut source)
        _coconut_union_variants = ('ELicense', 'EAnd', 'EOr')  #136 (line in Coconut source)

    @_coconut_tco  #150 (line in Coconut source)
    def __pretty__(self: LicenseExpression) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #150 (line in Coconut source)
        return _coconut_tail_call_of(_pretty)(self, 0)  #150 (line in Coconut source)


    @staticmethod  #152 (line in Coconut source)
    def __parsec__() -> ParsecParser[LicenseExpression]:  #153 (line in Coconut source)
        return _expression  #153 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #136 (line in Coconut source)
class ELicense(_coconut_union_LicenseExpression, _coconut.NamedTuple("ELicense", [("simple", 'SimpleLicenseExpression'), ("exception", 'Maybe[LicenseExceptionId]')]), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('simple', 'exception')  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        simple: SimpleLicenseExpression  #145 (line in Coconut source)
        exception: Maybe[LicenseExceptionId]  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (simple, exception,) = _coconut.data_field_getters(2)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('simple', 'exception'))  #145 (line in Coconut source)
class EAnd(_coconut_union_LicenseExpression, _coconut.NamedTuple("EAnd", [("left", 'LicenseExpression'), ("right", 'LicenseExpression')]), _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('left', 'right')  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        left: LicenseExpression  #146 (line in Coconut source)
        right: LicenseExpression  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #146 (line in Coconut source)
class EOr(_coconut_union_LicenseExpression, _coconut.NamedTuple("EOr", [("left", 'LicenseExpression'), ("right", 'LicenseExpression')]), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('left', 'right')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        left: LicenseExpression  #147 (line in Coconut source)
        right: LicenseExpression  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #147 (line in Coconut source)

if TYPE_CHECKING:  #136 (line in Coconut source)
    LicenseExpression: _coconut.typing.TypeAlias = ELicense | EAnd | EOr  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    _coconut_union_LicenseExpression.__union_variants__ = (ELicense, EAnd, EOr)  #136 (line in Coconut source)
    _coconut_union_LicenseExpression.__union__ = _coconut_union_LicenseExpression  #136 (line in Coconut source)
    LicenseExpression = _coconut_union_LicenseExpression  #136 (line in Coconut source)

if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _pretty(expr: LicenseExpression, d: int) -> Doc:  #156 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #156 (line in Coconut source)
            if _coconut.isinstance(expr, EAnd) or _coconut.isinstance(expr, EOr):  #156 (line in Coconut source)
                pass  #156 (line in Coconut source)
            elif _coconut.isinstance(expr, ELicense):  #156 (line in Coconut source)
                _coconut.match_unhandled(expr)  #156 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = expr[1]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #156 (line in Coconut source)
                    pass  #156 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #156 (line in Coconut source)
            else:  #156 (line in Coconut source)
                _coconut.match_must_be_total(expr)  #156 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #158 (line in Coconut source)
        if _coconut.isinstance(expr, ELicense) and _coconut.is_instance(expr.exception, _coconut_case_instance_0) and _coconut.bool():  #158 (line in Coconut source)
            _coconut_case_simple_0 = expr.simple  #158 (line in Coconut source)
            return pretty(_coconut_case_simple_0)  #158 (line in Coconut source)
        if _coconut.isinstance(expr, ELicense) and _coconut.isinstance(expr.exception, Just) and _coconut.bool():  #159 (line in Coconut source)
            _coconut_case_simple_1 = expr.simple  #159 (line in Coconut source)
            exception = _coconut.data_fields_tuple(_coconut.fields_of(Just)(expr.  #159 (line in Coconut source)
                exception))[0]  #160 (line in Coconut source)
            return ((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(pretty(_coconut_case_simple_1), text("WITH")), pretty(exception)))  #160 (line in Coconut source)
        if _coconut.isinstance(expr, EAnd):  #162 (line in Coconut source)
            _coconut_case_a_0 = expr.left  #162 (line in Coconut source)
            _coconut_case_b_0 = expr.right  #162 (line in Coconut source)
            return (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(_coconut_case_a_0, 0), text("AND")), _pretty(_coconut_case_b_0, 0))  #162 (line in Coconut source)
        if _coconut.isinstance(expr, EOr):  #163 (line in Coconut source)
            _coconut_case_a_1 = expr.left  #163 (line in Coconut source)
            _coconut_case_b_1 = expr.right  #163 (line in Coconut source)
            _coconut_where_doc_0 = (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(_coconut_case_a_1, 1), text("OR")), _pretty(_coconut_case_b_1, 1))  #164 (line in Coconut source)


            return parens(_coconut_where_doc_0) if d < 1 else _coconut_where_doc_0  #163 (line in Coconut source)

        raise _coconut.NotImplementedError  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('1 expr, d', {"expr": 'LicenseExpression', "d": 'int', "return": 'Doc'})  #156 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        if not _coconut_match_check_2:  #158 (line in Coconut source)
            if not TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], ELicense)) if _coconut_match_args_len == 2 else False  #158 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #158 (line in Coconut source)
                if _coconut_match_args_len == 2:  #158 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #158 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, ELicense)):  #158 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, ELicense, 'ELicense', 2)  #158 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #158 (line in Coconut source)
                            _coconut_match_set_name_simple = _coconut_match_temp_11[0]  #158 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[1]  #158 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #158 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #158 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                                        _coconut_match_check_2 = True  #158 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #158 (line in Coconut source)
                                    _coconut_match_check_2 = None  #158 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_12, Nothing, 'Nothing', 0, ())  #158 (line in Coconut source)
                if _coconut_match_check_2:  #158 (line in Coconut source)
                    simple = _coconut_match_set_name_simple  #158 (line in Coconut source)

                    return _coconut_tail_call_of(pretty)(simple)  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #159 (line in Coconut source)
                if _coconut_match_args_len == 2:  #159 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #159 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, ELicense)):  #159 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, ELicense, 'ELicense', 2)  #159 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #159 (line in Coconut source)
                            _coconut_match_set_name_simple = _coconut_match_temp_15[0]  #159 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15[1]  #159 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_16, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #159 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Just, 'Just', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                                if _coconut_match_temp_17 is not None:  #159 (line in Coconut source)
                                    _coconut_match_set_name_exception = _coconut_match_temp_17[0]  #159 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                                        _coconut_match_check_2 = True  #159 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #159 (line in Coconut source)
                                    _coconut_match_check_2 = None  #159 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_16, Just, 'Just', 1, ())  #159 (line in Coconut source)
                if _coconut_match_check_2:  #159 (line in Coconut source)
                    simple = _coconut_match_set_name_simple  #159 (line in Coconut source)
                    exception = _coconut_match_set_name_exception  #159 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))((_coconut_op_U3c_U2b_U3e)(pretty(simple), text("WITH")), pretty(exception))  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            if _coconut_match_args_len == 2:  #162 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, EAnd):  #162 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, EAnd, 'EAnd', 2)  #162 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_19[0]  #162 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_19[1]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                a = _coconut_match_set_name_a  #162 (line in Coconut source)
                b = _coconut_match_set_name_b  #162 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))((_coconut_op_U3c_U2b_U3e)(_pretty(a, 0), text("AND")), _pretty(b, 0))  #162 (line in Coconut source)

        if not _coconut_match_check_2:  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, EOr):  #163 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, EOr, 'EOr', 2)  #163 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_21  #163 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_22[0]  #163 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_22[1]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_2 = True  #163 (line in Coconut source)
            if _coconut_match_check_2:  #163 (line in Coconut source)
                a = _coconut_match_set_name_a  #163 (line in Coconut source)
                b = _coconut_match_set_name_b  #163 (line in Coconut source)
                d = _coconut_match_set_name_d  #163 (line in Coconut source)

                _coconut_where_doc_0 = (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(a, 1), text("OR")), _pretty(b, 1))  #164 (line in Coconut source)


                if d < 1:  #163 (line in Coconut source)
                    return _coconut_tail_call_of(parens)(_coconut_where_doc_0)  #163 (line in Coconut source)
                return _coconut_where_doc_0  #163 (line in Coconut source)


        if not _coconut_match_check_2:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #156 (line in Coconut source)




@_coconut_tco  #167 (line in Coconut source)
def _word(name: str) -> ParsecParser[str]:  #167 (line in Coconut source)
    return _coconut_tail_call_of(attempt)((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(skipMany1(space), string(name)), skipMany1(space)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #167 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def _joined(  #171 (line in Coconut source)
    word: str,  #172 (line in Coconut source)
    item: ParsecParser[LicenseExpression],  #173 (line in Coconut source)
    rest: ParsecParser[LicenseExpression],  #174 (line in Coconut source)
    join: _coconut.typing.Callable[[LicenseExpression, LicenseExpression], LicenseExpression]  #175 (line in Coconut source)
    ) -> ParsecParser[LicenseExpression]:  #176 (line in Coconut source)
    return _coconut_tail_call_of((bind))(item, (lambda a: option(a, ((_coconut_op_U2a_U3e)(_word(word), rest)).__fmap__(lambda b: join(a, b)))))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #171 (line in Coconut source)


_atom: ParsecParser[LicenseExpression] = ((_coconut_op_U3c_U7c_U3e)(  #180 (line in Coconut source)
    between((_coconut_op_U2a_U3e)(char("("), spaces), char(")"), lazy(lambda: _expression)),  #181 (line in Coconut source)
        ((bind)(parsec(SimpleLicenseExpression),  #183 (line in Coconut source)
            (lambda simple: optionMaybe((_coconut_op_U2a_U3e)(_word("WITH"), parsec(LicenseExceptionId))).__fmap__(  #184 (line in Coconut source)
                _coconut_partial(ELicense, simple)))))))  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)

_conjunction: ParsecParser[LicenseExpression] = _joined(  #191 (line in Coconut source)
    "AND", _atom, lazy(lambda: _conjunction), EAnd)  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)

_expression: ParsecParser[LicenseExpression] = _joined(  #195 (line in Coconut source)
    "OR", _conjunction, lazy(lambda: _expression), EOr)  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


def simpleLicenseExpression(name_: LicenseId) -> LicenseExpression:  #200 (line in Coconut source)
    """
    simpleLicenseExpression :: LicenseId -> LicenseExpression
    """  #203 (line in Coconut source)
    return ELicense(ELicenseId(name_), nothing)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleLicenseExpression)  #200 (line in Coconut source)


@deriving(Ord, Read)  #207 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AnyLicense'))  #208 (line in Coconut source)
class _coconut_union_AnyLicense(_coconut.union_base):  #208 (line in Coconut source)
    """
    data License = NONE | License LicenseExpression
        deriving (Eq, Ord, Show, Read)
    """  #212 (line in Coconut source)

    __slots__ = ()  #208 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NONE], _coconut.typing.Type[License]], ...]]'  #208 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyLicense]]'  #208 (line in Coconut source)
    else:  #208 (line in Coconut source)
        _coconut_union_variants = ('NONE', 'License')  #208 (line in Coconut source)

    if TYPE_CHECKING:  #218 (line in Coconut source)
        @_coconut_tco  #218 (line in Coconut source)
        def __pretty__(self: AnyLicense) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #218 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #218 (line in Coconut source)
                if _coconut.isinstance(self, NONE) or _coconut.isinstance(self, License):  #218 (line in Coconut source)
                    pass  #218 (line in Coconut source)
                else:  #218 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #218 (line in Coconut source)
            if _coconut.isinstance(self, NONE):  #220 (line in Coconut source)
                return text("NONE")  #220 (line in Coconut source)
            if _coconut.isinstance(self, License):  #221 (line in Coconut source)
                expression = self.expression  #221 (line in Coconut source)
                return pretty(expression)  #221 (line in Coconut source)

            raise _coconut.NotImplementedError  #218 (line in Coconut source)
    else:  #218 (line in Coconut source)
        @_coconut_tco  #218 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Doc'}, classdict=_coconut.locals())  #218 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #218 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #218 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #218 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
            if not _coconut_match_check_3:  #220 (line in Coconut source)
                if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #220 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, NONE):  #220 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, NONE, 'NONE', 0)  #220 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #220 (line in Coconut source)
                            if not _coconut_match_kwargs:  #220 (line in Coconut source)
                                _coconut_match_check_3 = True  #220 (line in Coconut source)
                if _coconut_match_check_3:  #220 (line in Coconut source)

                    return _coconut_tail_call_of(text)("NONE")  #220 (line in Coconut source)

            if not _coconut_match_check_3:  #221 (line in Coconut source)
                if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #221 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, License):  #221 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_25, License, 'License', 1)  #221 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #221 (line in Coconut source)
                            _coconut_match_set_name_expression = _coconut_match_temp_26[0]  #221 (line in Coconut source)
                            if not _coconut_match_kwargs:  #221 (line in Coconut source)
                                _coconut_match_check_3 = True  #221 (line in Coconut source)
                if _coconut_match_check_3:  #221 (line in Coconut source)
                    expression = _coconut_match_set_name_expression  #221 (line in Coconut source)

                    return _coconut_tail_call_of(pretty)(expression)  #221 (line in Coconut source)


            if _coconut_match_check_3 is False:  #218 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #218 (line in Coconut source)




    @staticmethod  #223 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def __parsec__() -> ParsecParser[AnyLicense]:  #224 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(attempt(string("NONE")).__fmap__(const(NONE())),  #225 (line in Coconut source)
            parsec(LicenseExpression).__fmap__(License))  #226 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #208 (line in Coconut source)
class NONE(_coconut_union_AnyLicense, _coconut.collections.namedtuple("NONE", ()), _coconut.union_variant):  #214 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ()  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)

class License(_coconut_union_AnyLicense, _coconut.NamedTuple("License", [("expression", 'LicenseExpression')]), _coconut.union_variant):  #215 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('expression',)  #215 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        expression: LicenseExpression  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expression,) = _coconut.data_field_getters(1)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expression',))  #215 (line in Coconut source)

if TYPE_CHECKING:  #208 (line in Coconut source)
    AnyLicense: _coconut.typing.TypeAlias = NONE | License  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    _coconut_union_AnyLicense.__union_variants__ = (NONE, License)  #208 (line in Coconut source)
    _coconut_union_AnyLicense.__union__ = _coconut_union_AnyLicense  #208 (line in Coconut source)
    AnyLicense = _coconut_union_AnyLicense  #208 (line in Coconut source)

__all__ = [  #230 (line in Coconut source)
    "AnyLicense",  #231 (line in Coconut source)
    "EAnd",  #232 (line in Coconut source)
    "ELicense",  #233 (line in Coconut source)
    "ELicenseId",  #234 (line in Coconut source)
    "ELicenseIdPlus",  #235 (line in Coconut source)
    "ELicenseRef",  #236 (line in Coconut source)
    "EOr",  #237 (line in Coconut source)
    "License",  #238 (line in Coconut source)
    "LicenseExpression",  #239 (line in Coconut source)
    "LicenseRef",  #240 (line in Coconut source)
    "mkLicenseRef",  #241 (line in Coconut source)
    "mkLicenseRef_",  #242 (line in Coconut source)
    "NONE",  #243 (line in Coconut source)
    "SimpleLicenseExpression",  #244 (line in Coconut source)
    "simpleLicenseExpression"]  #245 (line in Coconut source)
