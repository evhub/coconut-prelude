#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12c4059a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Distribution/License.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.License: licenses, as .cabal files had them before SPDX's.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Data.Char import isAlphaNum  #7 (line in Coconut source)
from prelude.Data.Maybe import fromMaybeNone  #8 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #9 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #9 (line in Coconut source)
from prelude.Distribution.Parsec import munch1  #9 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #9 (line in Coconut source)
from prelude.Distribution.Parsec import simpleParsec  #9 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #10 (line in Coconut source)
from prelude.Distribution.SPDX.License import AnyLicense  #11 (line in Coconut source)
from prelude.Distribution.SPDX.License import ELicense  #11 (line in Coconut source)
from prelude.Distribution.SPDX.License import ELicenseRef  #11 (line in Coconut source)
from prelude.Distribution.SPDX.License import NONE  #11 (line in Coconut source)
from prelude.Distribution.SPDX.License import mkLicenseRef_  #11 (line in Coconut source)
from prelude.Distribution.SPDX.License import simpleLicenseExpression  #11 (line in Coconut source)
from prelude.Distribution.SPDX.License import License as SPDXLicense  #19 (line in Coconut source)
from prelude.Distribution.SPDX.LicenseId import LicenseId  #20 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #21 (line in Coconut source)
from prelude.Distribution.Types.Version import mkVersion  #21 (line in Coconut source)
from prelude.Text.Parsec import char  #22 (line in Coconut source)
from prelude.Text.Parsec import optionMaybe  #22 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #23 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #23 (line in Coconut source)
from prelude.base.deriving import Ord  #24 (line in Coconut source)
from prelude.base.deriving import Read  #24 (line in Coconut source)
from prelude.base.deriving import deriving  #24 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #25 (line in Coconut source)
from prelude.base.show import show  #26 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Nothing  #27 (line in Coconut source)
from prelude.base.types import maybe  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)


@deriving(Ord, Read)  #30 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('License'))  #31 (line in Coconut source)
class _coconut_union_License(_coconut.union_base):  #31 (line in Coconut source)
    """
    data License = GPL (Maybe Version) | AGPL (Maybe Version)
        | LGPL (Maybe Version) | BSD2 | BSD3 | BSD4 | MIT | ISC | MPL Version
        | Apache (Maybe Version) | PublicDomain | AllRightsReserved
        | UnspecifiedLicense | OtherLicense | UnknownLicense String
        deriving (Eq, Ord, Show, Read)
    """  #38 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GPL], _coconut.typing.Type[AGPL], _coconut.typing.Type[LGPL], _coconut.typing.Type[BSD2], _coconut.typing.Type[BSD3], _coconut.typing.Type[BSD4], _coconut.typing.Type[MIT], _coconut.typing.Type[ISC], _coconut.typing.Type[MPL], _coconut.typing.Type[Apache], _coconut.typing.Type[PublicDomain], _coconut.typing.Type[AllRightsReserved], _coconut.typing.Type[UnspecifiedLicense], _coconut.typing.Type[OtherLicense], _coconut.typing.Type[UnknownLicense]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_License]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('GPL', 'AGPL', 'LGPL', 'BSD2', 'BSD3', 'BSD4', 'MIT', 'ISC', 'MPL', 'Apache', 'PublicDomain', 'AllRightsReserved', 'UnspecifiedLicense', 'OtherLicense', 'UnknownLicense')  #31 (line in Coconut source)

    if TYPE_CHECKING:  #57 (line in Coconut source)
        @_coconut_tco  #57 (line in Coconut source)
        def __pretty__(self: License) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)

            if _coconut.isinstance(self, GPL):  #59 (line in Coconut source)
                _coconut_case_version_0 = self.version  #59 (line in Coconut source)
                return _versioned("GPL", _coconut_case_version_0)  #59 (line in Coconut source)
            if _coconut.isinstance(self, LGPL):  #60 (line in Coconut source)
                _coconut_case_version_1 = self.version  #60 (line in Coconut source)
                return _versioned("LGPL", _coconut_case_version_1)  #60 (line in Coconut source)
            if _coconut.isinstance(self, AGPL):  #61 (line in Coconut source)
                _coconut_case_version_2 = self.version  #61 (line in Coconut source)
                return _versioned("AGPL", _coconut_case_version_2)  #61 (line in Coconut source)
            if _coconut.isinstance(self, MPL):  #62 (line in Coconut source)
                _coconut_case_version_3 = self.version  #62 (line in Coconut source)
                return _versioned("MPL", Just(_coconut_case_version_3))  #62 (line in Coconut source)
            if _coconut.isinstance(self, Apache):  #63 (line in Coconut source)
                _coconut_case_version_4 = self.version  #63 (line in Coconut source)
                return _versioned("Apache", _coconut_case_version_4)  #63 (line in Coconut source)
            if _coconut.isinstance(self, UnknownLicense):  #64 (line in Coconut source)
                name = self.name  #64 (line in Coconut source)
                return text(name)  #64 (line in Coconut source)
            return text(show(self))  #65 (line in Coconut source)

    else:  #57 (line in Coconut source)
        @_coconut_tco  #57 (line in Coconut source)
        @_coconut_match_params('0 self', {"return": 'Doc'}, classdict=_coconut.locals())  #57 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #57 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
            if not _coconut_match_check_0:  #59 (line in Coconut source)
                if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, GPL):  #59 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, GPL, 'GPL', 1)  #59 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #59 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_1[0]  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    version = _coconut_match_set_name_version  #59 (line in Coconut source)

                    return _coconut_tail_call_of(_versioned)("GPL", version)  #59 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #60 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, LGPL):  #60 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, LGPL, 'LGPL', 1)  #60 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #60 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_3[0]  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    version = _coconut_match_set_name_version  #60 (line in Coconut source)

                    return _coconut_tail_call_of(_versioned)("LGPL", version)  #60 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, AGPL):  #61 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, AGPL, 'AGPL', 1)  #61 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #61 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_5[0]  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_match_check_0:  #61 (line in Coconut source)
                    version = _coconut_match_set_name_version  #61 (line in Coconut source)

                    return _coconut_tail_call_of(_versioned)("AGPL", version)  #61 (line in Coconut source)

            if not _coconut_match_check_0:  #62 (line in Coconut source)
                if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, MPL):  #62 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, MPL, 'MPL', 1)  #62 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #62 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_7[0]  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_0 = True  #62 (line in Coconut source)
                if _coconut_match_check_0:  #62 (line in Coconut source)
                    version = _coconut_match_set_name_version  #62 (line in Coconut source)

                    return _coconut_tail_call_of(_versioned)("MPL", Just(version))  #62 (line in Coconut source)

            if not _coconut_match_check_0:  #63 (line in Coconut source)
                if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Apache):  #63 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, Apache, 'Apache', 1)  #63 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #63 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_9[0]  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_0 = True  #63 (line in Coconut source)
                if _coconut_match_check_0:  #63 (line in Coconut source)
                    version = _coconut_match_set_name_version  #63 (line in Coconut source)

                    return _coconut_tail_call_of(_versioned)("Apache", version)  #63 (line in Coconut source)

            if not _coconut_match_check_0:  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, UnknownLicense):  #64 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, UnknownLicense, 'UnknownLicense', 1)  #64 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #64 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_11[0]  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    name = _coconut_match_set_name_name  #64 (line in Coconut source)

                    return _coconut_tail_call_of(text)(name)  #64 (line in Coconut source)

            if not _coconut_match_check_0:  #65 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #65 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_12  #65 (line in Coconut source)
                    if not _coconut_match_kwargs:  #65 (line in Coconut source)
                        _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    self = _coconut_match_set_name_self  #65 (line in Coconut source)

                    return _coconut_tail_call_of(text)(show(self))  #65 (line in Coconut source)


            if _coconut_match_check_0 is False:  #57 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __parsec__() -> ParsecParser[License]:  #68 (line in Coconut source)
        return _coconut_tail_call_of((bind))(munch1(isAlphaNum),  #69 (line in Coconut source)
            (lambda name: optionMaybe((_coconut_op_U2a_U3e)(char("-"), parsec(Version))).__fmap__(_coconut_partial(_named, name))))  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #31 (line in Coconut source)
class GPL(_coconut_union_License, _coconut.NamedTuple("GPL", [("version", 'Maybe[Version]')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('version',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        version: Maybe[Version]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #40 (line in Coconut source)
class AGPL(_coconut_union_License, _coconut.NamedTuple("AGPL", [("version", 'Maybe[Version]')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('version',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        version: Maybe[Version]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #41 (line in Coconut source)
class LGPL(_coconut_union_License, _coconut.NamedTuple("LGPL", [("version", 'Maybe[Version]')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('version',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        version: Maybe[Version]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #42 (line in Coconut source)
class BSD2(_coconut_union_License, _coconut.collections.namedtuple("BSD2", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class BSD3(_coconut_union_License, _coconut.collections.namedtuple("BSD3", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class BSD4(_coconut_union_License, _coconut.collections.namedtuple("BSD4", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class MIT(_coconut_union_License, _coconut.collections.namedtuple("MIT", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class ISC(_coconut_union_License, _coconut.collections.namedtuple("ISC", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class MPL(_coconut_union_License, _coconut.NamedTuple("MPL", [("version", 'Version')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('version',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        version: Version  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #48 (line in Coconut source)
class Apache(_coconut_union_License, _coconut.NamedTuple("Apache", [("version", 'Maybe[Version]')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('version',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        version: Maybe[Version]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #49 (line in Coconut source)
class PublicDomain(_coconut_union_License, _coconut.collections.namedtuple("PublicDomain", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class AllRightsReserved(_coconut_union_License, _coconut.collections.namedtuple("AllRightsReserved", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class UnspecifiedLicense(_coconut_union_License, _coconut.collections.namedtuple("UnspecifiedLicense", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class OtherLicense(_coconut_union_License, _coconut.collections.namedtuple("OtherLicense", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class UnknownLicense(_coconut_union_License, _coconut.NamedTuple("UnknownLicense", [("name", 'str')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('name',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        name: str  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #54 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    License: _coconut.typing.TypeAlias = GPL | AGPL | LGPL | BSD2 | BSD3 | BSD4 | MIT | ISC | MPL | Apache | PublicDomain | AllRightsReserved | UnspecifiedLicense | OtherLicense | UnknownLicense  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_License.__union_variants__ = (GPL, AGPL, LGPL, BSD2, BSD3, BSD4, MIT, ISC, MPL, Apache, PublicDomain, AllRightsReserved, UnspecifiedLicense, OtherLicense, UnknownLicense)  #31 (line in Coconut source)
    _coconut_union_License.__union__ = _coconut_union_License  #31 (line in Coconut source)
    License = _coconut_union_License  #31 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def _versioned(name: str, version: Maybe[Version]) -> Doc:  #74 (line in Coconut source)
    return _coconut_tail_call_of(text)(name + maybe("", lambda v: f"-{prettyShow(v)}", version))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_versioned)  #74 (line in Coconut source)


_WITH_VERSION = {"GPL": GPL, "LGPL": LGPL, "AGPL": AGPL, "Apache": Apache}  #78 (line in Coconut source)

_PLAIN: T.Dict[str, License] = {  #80 (line in Coconut source)
    "BSD2": BSD2(),  #81 (line in Coconut source)
    "BSD3": BSD3(),  #82 (line in Coconut source)
    "BSD4": BSD4(),  #83 (line in Coconut source)
    "ISC": ISC(),  #84 (line in Coconut source)
    "MIT": MIT(),  #85 (line in Coconut source)
    "PublicDomain": PublicDomain(),  #86 (line in Coconut source)
    "AllRightsReserved": AllRightsReserved(),  #87 (line in Coconut source)
    "OtherLicense": OtherLicense()}  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def _named(name: str, version: Maybe[Version]) -> License:  #92 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        if name in _WITH_VERSION:  #94 (line in Coconut source)
            return _WITH_VERSION[name](version)  #94 (line in Coconut source)
        if name == "MPL" and _coconut.isinstance(version, Just):  #95 (line in Coconut source)
            _coconut_case_version_5 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(version))[0]  #95 (line in Coconut source)
            return MPL(_coconut_case_version_5)  #95 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #96 (line in Coconut source)
        if _coconut.is_instance(version, _coconut_case_instance_0):  #96 (line in Coconut source)
            if name in _PLAIN:  #96 (line in Coconut source)
                return _PLAIN[name]  #96 (line in Coconut source)
        _coconut_case_version_6 = _coconut_sentinel  #97 (line in Coconut source)
        return (  #97 (line in Coconut source)
            UnknownLicense(name + maybe("", lambda v: f"-{prettyShow(v)}", _coconut_case_version_6)))  #98 (line in Coconut source)


else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('0 name, version', {"name": 'str', "version": 'Maybe[Version]', "return": 'License'})  #92 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("version" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #94 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("version")  #94 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_13  #94 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_temp_14  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                name = _coconut_match_set_name_name  #94 (line in Coconut source)
                version = _coconut_match_set_name_version  #94 (line in Coconut source)
                if name in _WITH_VERSION:  #94 (line in Coconut source)

                    return _coconut_tail_call_of(_WITH_VERSION[name])(version)  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut_match_check_1 = False  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2:  #95 (line in Coconut source)
                if _coconut_match_args[0] == "MPL":  #95 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #95 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Just, 'Just', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #95 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_16[0]  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_1 = True  #95 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #95 (line in Coconut source)
                            _coconut_match_check_1 = None  #95 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Just, 'Just', 1, ())  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                version = _coconut_match_set_name_version  #95 (line in Coconut source)

                return MPL(version)  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #96 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #96 (line in Coconut source)
                        _coconut_match_check_1 = None  #96 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, Nothing, 'Nothing', 0, ())  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                name = _coconut_match_set_name_name  #96 (line in Coconut source)
                if name in _PLAIN:  #96 (line in Coconut source)

                    return _PLAIN[name]  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut_match_check_1 = False  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("version" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #97 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("version")  #97 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_19  #97 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_temp_20  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                name = _coconut_match_set_name_name  #97 (line in Coconut source)
                version = _coconut_match_set_name_version  #97 (line in Coconut source)

                return (UnknownLicense(name + maybe("", lambda v: f"-{prettyShow(v)}", version)))  #98 (line in Coconut source)



        if not _coconut_match_check_1:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #92 (line in Coconut source)




_V2 = Just(mkVersion([2,]))  #102 (line in Coconut source)
_V3 = Just(mkVersion([3,]))  #103 (line in Coconut source)

#: knownLicenses :: [License]
knownLicenses: _coconut.typing.Sequence[License] = [  #106 (line in Coconut source)
    GPL(nothing),  #107 (line in Coconut source)
    GPL(_V2),  #108 (line in Coconut source)
    GPL(_V3),  #109 (line in Coconut source)
    LGPL(nothing),  #110 (line in Coconut source)
    LGPL(Just(mkVersion([2, 1]))),  #111 (line in Coconut source)
    LGPL(_V3),  #112 (line in Coconut source)
    AGPL(nothing),  #113 (line in Coconut source)
    AGPL(_V3),  #114 (line in Coconut source)
    BSD2(),  #115 (line in Coconut source)
    BSD3(),  #116 (line in Coconut source)
    MIT(),  #117 (line in Coconut source)
    ISC(),  #118 (line in Coconut source)
    MPL(mkVersion([2, 0])),  #119 (line in Coconut source)
    Apache(nothing),  #120 (line in Coconut source)
    Apache(Just(mkVersion([2, 0]))),  #121 (line in Coconut source)
    PublicDomain(),  #122 (line in Coconut source)
    AllRightsReserved(),  #123 (line in Coconut source)
    OtherLicense()]  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)

_SPDX: T.Dict[License, str] = {  #127 (line in Coconut source)
    GPL(_V2): "GPL-2.0-only",  #128 (line in Coconut source)
    GPL(_V3): "GPL-3.0-only",  #129 (line in Coconut source)
    LGPL(Just(mkVersion([2, 1]))): "LGPL-2.1-only",  #130 (line in Coconut source)
    LGPL(_V3): "LGPL-3.0-only",  #131 (line in Coconut source)
    AGPL(_V3): "AGPL-3.0-only",  #132 (line in Coconut source)
    BSD2(): "BSD-2-Clause",  #133 (line in Coconut source)
    BSD3(): "BSD-3-Clause",  #134 (line in Coconut source)
    BSD4(): "BSD-4-Clause",  #135 (line in Coconut source)
    MIT(): "MIT",  #136 (line in Coconut source)
    ISC(): "ISC",  #137 (line in Coconut source)
    MPL(mkVersion([2, 0])): "MPL-2.0",  #138 (line in Coconut source)
    Apache(Just(mkVersion([2, 0]))): "Apache-2.0"}  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def licenseToSPDX(license_: License) -> AnyLicense:  #143 (line in Coconut source)
        """
    licenseToSPDX :: License -> SPDX.License
    """  #143 (line in Coconut source)


        if (_coconut.isinstance(license_, AllRightsReserved) or _coconut.isinstance(license_, UnspecifiedLicense)):  #150 (line in Coconut source)
            return NONE()  #150 (line in Coconut source)
        if license_ in _SPDX:  #151 (line in Coconut source)
            return (SPDXLicense(simpleLicenseExpression(LicenseId(_SPDX[license_]))))  #152 (line in Coconut source)
        return SPDXLicense(  #154 (line in Coconut source)
            ELicense(ELicenseRef(mkLicenseRef_(nothing, prettyShow(license_))), nothing))  #155 (line in Coconut source)


else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('0 license_', {"license_": 'License', "return": 'AnyLicense'})  #143 (line in Coconut source)
    def licenseToSPDX(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """
    licenseToSPDX :: License -> SPDX.License
    """  #143 (line in Coconut source)


        _coconut_match_check_2 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #143 (line in Coconut source)
        if not _coconut_match_check_2:  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                _coconut_match_check_2 = False  #150 (line in Coconut source)
                if not _coconut_match_check_2:  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, AllRightsReserved):  #150 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, AllRightsReserved, 'AllRightsReserved', 0)  #150 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #150 (line in Coconut source)
                            _coconut_match_check_2 = True  #150 (line in Coconut source)

                if not _coconut_match_check_2:  #150 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, UnspecifiedLicense):  #150 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, UnspecifiedLicense, 'UnspecifiedLicense', 0)  #150 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #150 (line in Coconut source)
                            _coconut_match_check_2 = True  #150 (line in Coconut source)

            if _coconut_match_check_2:  #150 (line in Coconut source)

                return _coconut_tail_call_of(NONE)()  #150 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("license_" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("license_")  #151 (line in Coconut source)
                _coconut_match_set_name_license_ = _coconut_match_temp_25  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                license_ = _coconut_match_set_name_license_  #151 (line in Coconut source)
                if license_ in _SPDX:  #151 (line in Coconut source)

                    return _coconut_tail_call_of(SPDXLicense)(simpleLicenseExpression(LicenseId(_SPDX[license_])))  #152 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut_match_check_2 = False  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("license_" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("license_")  #154 (line in Coconut source)
                _coconut_match_set_name_license_ = _coconut_match_temp_26  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                license_ = _coconut_match_set_name_license_  #154 (line in Coconut source)

                return _coconut_tail_call_of(SPDXLicense)(  #154 (line in Coconut source)
                    ELicense(ELicenseRef(mkLicenseRef_(nothing, prettyShow(license_))), nothing))  #155 (line in Coconut source)



        if _coconut_match_check_2 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def licenseToSPDX', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




_FROM_SPDX: T.Dict[AnyLicense, License] = {  #159 (line in Coconut source)
    licenseToSPDX(known): known for known in knownLicenses if known in _SPDX}  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)


if TYPE_CHECKING:  #164 (line in Coconut source)
    def licenseFromSPDX(license_: AnyLicense) -> License:  #164 (line in Coconut source)
        """
    licenseFromSPDX :: SPDX.License -> License
    """  #164 (line in Coconut source)


        _coconut_case_fields_2 = _coconut_match_fields(None, NONE, 'NONE', 0)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(NONE, _coconut.typing.cast(NONE, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #171 (line in Coconut source)
        if _coconut.is_instance(license_, _coconut_case_instance_1):  #171 (line in Coconut source)
            return AllRightsReserved()  #171 (line in Coconut source)
        if license_ in _FROM_SPDX:  #172 (line in Coconut source)
            return _FROM_SPDX[license_]  #172 (line in Coconut source)
        _coconut_where_name_0 = prettyShow(license_)  #177 (line in Coconut source)


        return (  #173 (line in Coconut source)
            (UnknownLicense("".join(filter(isAlphaNum, _coconut_where_name_0))) if  #175 (line in Coconut source)
            (__coconut_none_coalesce_0__ := fromMaybeNone(simpleParsec(License, _coconut_where_name_0))) is None else __coconut_none_coalesce_0__))  #174 (line in Coconut source)

else:  #164 (line in Coconut source)
    @_coconut_match_params('0 license_', {"license_": 'AnyLicense', "return": 'License'})  #164 (line in Coconut source)
    def licenseFromSPDX(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
        """
    licenseFromSPDX :: SPDX.License -> License
    """  #164 (line in Coconut source)


        _coconut_match_check_3 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #164 (line in Coconut source)
        if not _coconut_match_check_3:  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, NONE if TYPE_CHECKING or _coconut_type(NONE) is _coconut_type else _coconut_checkable(NONE)):  #171 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, NONE, 'NONE', 0)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_3 = True  #171 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #171 (line in Coconut source)
                        _coconut_match_check_3 = None  #171 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, NONE, 'NONE', 0, ())  #171 (line in Coconut source)
            if _coconut_match_check_3:  #171 (line in Coconut source)

                return AllRightsReserved()  #171 (line in Coconut source)

        if not _coconut_match_check_3:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("license_" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("license_")  #172 (line in Coconut source)
                _coconut_match_set_name_license_ = _coconut_match_temp_29  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_3 = True  #172 (line in Coconut source)
            if _coconut_match_check_3:  #172 (line in Coconut source)
                license_ = _coconut_match_set_name_license_  #172 (line in Coconut source)
                if license_ in _FROM_SPDX:  #172 (line in Coconut source)

                    return _FROM_SPDX[license_]  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut_match_check_3 = False  #172 (line in Coconut source)

        if not _coconut_match_check_3:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("license_" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("license_")  #173 (line in Coconut source)
                _coconut_match_set_name_license_ = _coconut_match_temp_30  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_3 = True  #173 (line in Coconut source)
            if _coconut_match_check_3:  #173 (line in Coconut source)
                license_ = _coconut_match_set_name_license_  #173 (line in Coconut source)

                _coconut_where_name_0 = prettyShow(license_)  #177 (line in Coconut source)


                return ((UnknownLicense("".join(filter(isAlphaNum, _coconut_where_name_0))) if  #175 (line in Coconut source)
                    (__coconut_none_coalesce_0__ := fromMaybeNone(simpleParsec(License, _coconut_where_name_0))) is None else __coconut_none_coalesce_0__))  #174 (line in Coconut source)


        if not _coconut_match_check_3:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def licenseFromSPDX', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #164 (line in Coconut source)




__all__ = [  #180 (line in Coconut source)
    "AGPL",  #181 (line in Coconut source)
    "AllRightsReserved",  #182 (line in Coconut source)
    "Apache",  #183 (line in Coconut source)
    "BSD2",  #184 (line in Coconut source)
    "BSD3",  #185 (line in Coconut source)
    "BSD4",  #186 (line in Coconut source)
    "GPL",  #187 (line in Coconut source)
    "ISC",  #188 (line in Coconut source)
    "knownLicenses",  #189 (line in Coconut source)
    "LGPL",  #190 (line in Coconut source)
    "License",  #191 (line in Coconut source)
    "licenseFromSPDX",  #192 (line in Coconut source)
    "licenseToSPDX",  #193 (line in Coconut source)
    "MIT",  #194 (line in Coconut source)
    "MPL",  #195 (line in Coconut source)
    "OtherLicense",  #196 (line in Coconut source)
    "PublicDomain",  #197 (line in Coconut source)
    "UnknownLicense",  #198 (line in Coconut source)
    "UnspecifiedLicense"]  #199 (line in Coconut source)
