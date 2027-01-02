#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcad3ec71

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/VersionRange.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.VersionRange: ranges of versions, such as >=1.2 && <2.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Distribution.CabalSpecVersion import CabalSpecV1_6  #7 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV1_8  #7 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV1_22  #7 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV2_0  #7 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_0  #7 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_4  #7 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #7 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #16 (line in Coconut source)
from prelude.Distribution.Parsec import askCabalSpecVersion  #16 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #16 (line in Coconut source)
from prelude.Distribution.Parsec import munch1  #16 (line in Coconut source)
from prelude.Distribution.Parsec import parsecWarning  #16 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTVersionOperator  #23 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTVersionWildcard  #23 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #24 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #24 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #25 (line in Coconut source)
from prelude.Distribution.Types.Version import alterVersion  #25 (line in Coconut source)
from prelude.Distribution.Types.Version import mkVersion  #25 (line in Coconut source)
from prelude.Distribution.Types.Version import version0  #25 (line in Coconut source)
from prelude.Distribution.Types.Version import versionDigitParser  #25 (line in Coconut source)
from prelude.Distribution.Types.Version import versionNumbers  #25 (line in Coconut source)
from prelude.Distribution.Types.Version import _tags  #25 (line in Coconut source)
from prelude.Text.Parsec import between  #34 (line in Coconut source)
from prelude.Text.Parsec import char  #34 (line in Coconut source)
from prelude.Text.Parsec import label  #34 (line in Coconut source)
from prelude.Text.Parsec import lazy  #34 (line in Coconut source)
from prelude.Text.Parsec import sepBy1  #34 (line in Coconut source)
from prelude.Text.Parsec import spaces  #34 (line in Coconut source)
from prelude.Text.Parsec import string  #34 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #34 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #44 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #44 (line in Coconut source)
from prelude.Text.PrettyPrint import parens  #44 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #44 (line in Coconut source)
from prelude.base.classes import pure  #45 (line in Coconut source)
from prelude.base.deriving import Ord  #46 (line in Coconut source)
from prelude.base.deriving import Read  #46 (line in Coconut source)
from prelude.base.deriving import deriving  #46 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #47 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #47 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #47 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #47 (line in Coconut source)
from prelude.base.show import show  #48 (line in Coconut source)
from prelude.base.types import Unit  #49 (line in Coconut source)


@deriving(Ord, Read)  #52 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('VersionRange'))  #53 (line in Coconut source)
class _coconut_union_VersionRange(_coconut.union_base):  #53 (line in Coconut source)
    """
    data VersionRange = ThisVersion Version | LaterVersion Version
        | OrLaterVersion Version | EarlierVersion Version
        | OrEarlierVersion Version | MajorBoundVersion Version
        | UnionVersionRanges VersionRange VersionRange
        | IntersectVersionRanges VersionRange VersionRange
        deriving (Eq, Ord, Show, Read)
    """  #61 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ThisVersion], _coconut.typing.Type[LaterVersion], _coconut.typing.Type[OrLaterVersion], _coconut.typing.Type[EarlierVersion], _coconut.typing.Type[OrEarlierVersion], _coconut.typing.Type[MajorBoundVersion], _coconut.typing.Type[UnionVersionRanges], _coconut.typing.Type[IntersectVersionRanges]], ...]]'  #53 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VersionRange]]'  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        _coconut_union_variants = ('ThisVersion', 'LaterVersion', 'OrLaterVersion', 'EarlierVersion', 'OrEarlierVersion', 'MajorBoundVersion', 'UnionVersionRanges', 'IntersectVersionRanges')  #53 (line in Coconut source)

    if TYPE_CHECKING:  #73 (line in Coconut source)
        @_coconut_tco  #73 (line in Coconut source)
        def __prettyVersioned__(self: VersionRange, csv: CabalSpecVersion) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)

            if _coconut.isinstance(self, IntersectVersionRanges) and _coconut.isinstance(self.left, OrLaterVersion) and _coconut.isinstance(self.right, EarlierVersion) and _coconut.bool():  #77 (line in Coconut source)
                v = self.left.version  #79 (line in Coconut source)
                u = self.right.version  #79 (line in Coconut source)
                if csv <= CabalSpecV1_6() and u == wildcardUpperBound(v):  #79 (line in Coconut source)
                    return text(f"=={prettyShow(v)}.*")  #80 (line in Coconut source)
            vr = self  #81 (line in Coconut source)
            return _pretty(vr, 0)  #81 (line in Coconut source)

    else:  #73 (line in Coconut source)
        @_coconut_tco  #73 (line in Coconut source)
        @_coconut_match_params('1 self, csv', {"csv": 'CabalSpecVersion', "return": 'Doc'}, classdict=_coconut.locals())  #73 (line in Coconut source)
        def __prettyVersioned__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #73 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #73 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
            # formats up to 1.6 only have && in wildcards
            if not _coconut_match_check_0:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("csv" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("csv")  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, IntersectVersionRanges):  #76 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, IntersectVersionRanges, 'IntersectVersionRanges', 2)  #76 (line in Coconut source)
                        _coconut_match_set_name_csv = _coconut_match_temp_1  #76 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #76 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #76 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_2[1]  #76 (line in Coconut source)
                            if (  #76 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_3, OrLaterVersion)) and (_coconut.isinstance(_coconut_match_temp_4, EarlierVersion)):  #77 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, OrLaterVersion, 'OrLaterVersion', 1)  #76 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, EarlierVersion, 'EarlierVersion', 1)  #76 (line in Coconut source)
                                if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None):  #76 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_5[0]  #76 (line in Coconut source)
                                    _coconut_match_set_name_u = _coconut_match_temp_6[0]  #76 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                        _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    v = _coconut_match_set_name_v  #76 (line in Coconut source)
                    u = _coconut_match_set_name_u  #76 (line in Coconut source)
                    csv = _coconut_match_set_name_csv  #76 (line in Coconut source)
                    if csv <= CabalSpecV1_6() and u == wildcardUpperBound(v):  #79 (line in Coconut source)

                        return _coconut_tail_call_of(text)(f"=={prettyShow(v)}.*")  #80 (line in Coconut source)
                    else:  #79 (line in Coconut source)
                        _coconut_match_check_0 = False  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("vr" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                    _coconut_match_set_name_vr = _coconut_match_args[0]  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    vr = _coconut_match_set_name_vr  #81 (line in Coconut source)

                    return _coconut_tail_call_of(_pretty)(vr, 0)  #81 (line in Coconut source)


            if _coconut_match_check_0 is False:  #73 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __prettyVersioned__', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




    @staticmethod  #83 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def __parsec__() -> ParsecParser[VersionRange]:  #84 (line in Coconut source)
        return _coconut_tail_call_of((bind))(askCabalSpecVersion, _coconut_partial(versionRangeParser, versionDigitParser))  #85 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)
class ThisVersion(_coconut_union_VersionRange, _coconut.NamedTuple("ThisVersion", [("version", 'Version')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('version',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        version: Version  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #63 (line in Coconut source)
class LaterVersion(_coconut_union_VersionRange, _coconut.NamedTuple("LaterVersion", [("version", 'Version')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('version',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        version: Version  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #64 (line in Coconut source)
class OrLaterVersion(_coconut_union_VersionRange, _coconut.NamedTuple("OrLaterVersion", [("version", 'Version')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('version',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        version: Version  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #65 (line in Coconut source)
class EarlierVersion(_coconut_union_VersionRange, _coconut.NamedTuple("EarlierVersion", [("version", 'Version')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('version',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        version: Version  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #66 (line in Coconut source)
class OrEarlierVersion(_coconut_union_VersionRange, _coconut.NamedTuple("OrEarlierVersion", [("version", 'Version')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('version',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        version: Version  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #67 (line in Coconut source)
class MajorBoundVersion(_coconut_union_VersionRange, _coconut.NamedTuple("MajorBoundVersion", [("version", 'Version')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('version',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        version: Version  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #68 (line in Coconut source)
class UnionVersionRanges(_coconut_union_VersionRange, _coconut.NamedTuple("UnionVersionRanges", [("left", 'VersionRange'), ("right", 'VersionRange')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('left', 'right')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        left: VersionRange  #69 (line in Coconut source)
        right: VersionRange  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #69 (line in Coconut source)
class IntersectVersionRanges(_coconut_union_VersionRange, _coconut.NamedTuple("IntersectVersionRanges", [("left", 'VersionRange'), ("right", 'VersionRange')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('left', 'right')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        left: VersionRange  #70 (line in Coconut source)
        right: VersionRange  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #70 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    VersionRange: _coconut.typing.TypeAlias = ThisVersion | LaterVersion | OrLaterVersion | EarlierVersion | OrEarlierVersion | MajorBoundVersion | UnionVersionRanges | IntersectVersionRanges  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_VersionRange.__union_variants__ = (ThisVersion, LaterVersion, OrLaterVersion, EarlierVersion, OrEarlierVersion, MajorBoundVersion, UnionVersionRanges, IntersectVersionRanges)  #53 (line in Coconut source)
    _coconut_union_VersionRange.__union__ = _coconut_union_VersionRange  #53 (line in Coconut source)
    VersionRange = _coconut_union_VersionRange  #53 (line in Coconut source)

_OPERATORS = {  #88 (line in Coconut source)
    ThisVersion: "==",  #89 (line in Coconut source)
    LaterVersion: ">",  #90 (line in Coconut source)
    OrLaterVersion: ">=",  #91 (line in Coconut source)
    EarlierVersion: "<",  #92 (line in Coconut source)
    OrEarlierVersion: "<=",  #93 (line in Coconut source)
    MajorBoundVersion: "^>="}  #94 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def _pretty(vr: VersionRange, d: int) -> Doc:  #98 (line in Coconut source)

        if _coconut.isinstance(vr, UnionVersionRanges):  #100 (line in Coconut source)
            _coconut_case_a_0 = vr.left  #100 (line in Coconut source)
            _coconut_case_b_0 = vr.right  #100 (line in Coconut source)
            _coconut_where_doc_0 = (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(_coconut_case_a_0, 1), text("||")), _pretty(_coconut_case_b_0, 0))  #101 (line in Coconut source)
            return parens(_coconut_where_doc_0) if d > 0 else _coconut_where_doc_0  #100 (line in Coconut source)

        if _coconut.isinstance(vr, IntersectVersionRanges):  #102 (line in Coconut source)
            _coconut_case_a_1 = vr.left  #102 (line in Coconut source)
            _coconut_case_b_1 = vr.right  #102 (line in Coconut source)
            _coconut_where_doc_1 = (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(_coconut_case_a_1, 2), text("&&")), _pretty(_coconut_case_b_1, 1))  #103 (line in Coconut source)
            return parens(_coconut_where_doc_1) if d > 1 else _coconut_where_doc_1  #102 (line in Coconut source)

        return (_coconut_op_U3c_U3e)(text(_OPERATORS[type(vr)]), pretty(T.cast(T.Any, vr).version))  #104 (line in Coconut source)


# Making ranges:

#: anyVersion :: VersionRange
else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 vr, d', {"vr": 'VersionRange', "d": 'int', "return": 'Doc'})  #98 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #98 (line in Coconut source)
        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, UnionVersionRanges):  #100 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, UnionVersionRanges, 'UnionVersionRanges', 2)  #100 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_8  #100 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_9[1]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                a = _coconut_match_set_name_a  #100 (line in Coconut source)
                b = _coconut_match_set_name_b  #100 (line in Coconut source)
                d = _coconut_match_set_name_d  #100 (line in Coconut source)

                _coconut_where_doc_0 = (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(a, 1), text("||")), _pretty(b, 0))  #101 (line in Coconut source)
                if d > 0:  #100 (line in Coconut source)
                    return _coconut_tail_call_of(parens)(_coconut_where_doc_0)  #100 (line in Coconut source)
                return _coconut_where_doc_0  #100 (line in Coconut source)


        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, IntersectVersionRanges):  #102 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, IntersectVersionRanges, 'IntersectVersionRanges', 2)  #102 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_11  #102 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_12[0]  #102 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_12[1]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                a = _coconut_match_set_name_a  #102 (line in Coconut source)
                b = _coconut_match_set_name_b  #102 (line in Coconut source)
                d = _coconut_match_set_name_d  #102 (line in Coconut source)

                _coconut_where_doc_1 = (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(a, 2), text("&&")), _pretty(b, 1))  #103 (line in Coconut source)
                if d > 1:  #102 (line in Coconut source)
                    return _coconut_tail_call_of(parens)(_coconut_where_doc_1)  #102 (line in Coconut source)
                return _coconut_where_doc_1  #102 (line in Coconut source)


        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("vr" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                _coconut_match_set_name_vr = _coconut_match_args[0]  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                vr = _coconut_match_set_name_vr  #104 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text(_OPERATORS[type(vr)]), pretty(T.cast(T.Any, vr).version))  #104 (line in Coconut source)






        if _coconut_match_check_1 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




anyVersion: VersionRange = OrLaterVersion(version0)  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)

#: noVersion :: VersionRange
noVersion: VersionRange = EarlierVersion(version0)  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


def thisVersion(v: Version) -> VersionRange:  #116 (line in Coconut source)
    """
    thisVersion :: Version -> VersionRange
    """  #119 (line in Coconut source)
    return ThisVersion(v)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thisVersion)  #116 (line in Coconut source)


def notThisVersion(v: Version) -> VersionRange:  #123 (line in Coconut source)
    """
    notThisVersion :: Version -> VersionRange
    """  #126 (line in Coconut source)
    return UnionVersionRanges(EarlierVersion(v), LaterVersion(v))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notThisVersion)  #123 (line in Coconut source)


def laterVersion(v: Version) -> VersionRange:  #130 (line in Coconut source)
    """
    laterVersion :: Version -> VersionRange
    """  #133 (line in Coconut source)
    return LaterVersion(v)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laterVersion)  #130 (line in Coconut source)


def orLaterVersion(v: Version) -> VersionRange:  #137 (line in Coconut source)
    """
    orLaterVersion :: Version -> VersionRange
    """  #140 (line in Coconut source)
    return OrLaterVersion(v)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orLaterVersion)  #137 (line in Coconut source)


def earlierVersion(v: Version) -> VersionRange:  #144 (line in Coconut source)
    """
    earlierVersion :: Version -> VersionRange
    """  #147 (line in Coconut source)
    return EarlierVersion(v)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(earlierVersion)  #144 (line in Coconut source)


def orEarlierVersion(v: Version) -> VersionRange:  #151 (line in Coconut source)
    """
    orEarlierVersion :: Version -> VersionRange
    """  #154 (line in Coconut source)
    return OrEarlierVersion(v)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orEarlierVersion)  #151 (line in Coconut source)


def unionVersionRanges(a: VersionRange, b: VersionRange) -> VersionRange:  #158 (line in Coconut source)
    """
    unionVersionRanges :: VersionRange -> VersionRange -> VersionRange
    """  #161 (line in Coconut source)
    return UnionVersionRanges(a, b)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionVersionRanges)  #158 (line in Coconut source)


def intersectVersionRanges(a: VersionRange, b: VersionRange) -> VersionRange:  #165 (line in Coconut source)
    """
    intersectVersionRanges :: VersionRange -> VersionRange -> VersionRange
    """  #168 (line in Coconut source)
    return IntersectVersionRanges(a, b)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectVersionRanges)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def withinVersion(v: Version) -> VersionRange:  #172 (line in Coconut source)
    """
    withinVersion :: Version -> VersionRange
    -- ==1.2.*, for 1.2
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(intersectVersionRanges)(OrLaterVersion(v), EarlierVersion(wildcardUpperBound(v)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withinVersion)  #172 (line in Coconut source)


def majorBoundVersion(v: Version) -> VersionRange:  #180 (line in Coconut source)
    """
    majorBoundVersion :: Version -> VersionRange
    -- ^>=1.2.3, which is >=1.2.3 && <1.3
    """  #184 (line in Coconut source)
    return MajorBoundVersion(v)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(majorBoundVersion)  #180 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    def _majorBound(numbers: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #188 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((numbers,)))  #190 (line in Coconut source)
        if _coconut.isinstance(numbers, _coconut.abc.Sequence) and not _coconut.isinstance(numbers, (_coconut.str, _coconut.bytes)) and _coconut.len(numbers) == 0:  #190 (line in Coconut source)
            return [0, 1]  #190 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((numbers,)))  #191 (line in Coconut source)
        if _coconut.isinstance(numbers, _coconut.abc.Sequence) and not _coconut.isinstance(numbers, (_coconut.str, _coconut.bytes)) and _coconut.len(numbers) == 1:  #191 (line in Coconut source)
            m = numbers[0]  # pyright: ignore[reportGeneralTypeIssues]  #191 (line in Coconut source)
            return [m, 1]  #191 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((numbers,)))  #192 (line in Coconut source)
        if _coconut.isinstance(numbers, _coconut.abc.Sequence) and not _coconut.isinstance(numbers, (_coconut.str, _coconut.bytes)) and _coconut.len(numbers) >= 2:  #192 (line in Coconut source)
            m1 = numbers[0]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
            m2 = numbers[1]  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
            return [m1, m2 + 1]  #192 (line in Coconut source)


        #: majorUpperBound :: Version -> Version
        #: -- the next major version (1.3, for 1.2.3)
        raise _coconut.NotImplementedError  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    @_coconut_match_params('1 numbers', {"numbers": '_coconut.typing.Sequence[int]', "return": '_coconut.typing.Sequence[int]'})  #188 (line in Coconut source)
    def _majorBound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        if not _coconut_match_check_2:  #190 (line in Coconut source)
            if not TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #190 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #190 (line in Coconut source)
                if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #190 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 0):  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_2 = True  #190 (line in Coconut source)
                if _coconut_match_check_2:  #190 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #190 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)

                    return [0, 1]  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #191 (line in Coconut source)
                if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #191 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 1):  #191 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_14[0]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_2 = True  #191 (line in Coconut source)
                if _coconut_match_check_2:  #191 (line in Coconut source)
                    m = _coconut_match_set_name_m  #191 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #191 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([m])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #191 (line in Coconut source)

                    return [m, 1]  #191 (line in Coconut source)

        if not _coconut_match_check_2:  #192 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 2:  #192 (line in Coconut source)
                if _coconut_match_args_len == 1:  #192 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #192 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) >= 2):  #192 (line in Coconut source)
                        _coconut_match_set_name_m1 = _coconut_match_temp_15[0]  #192 (line in Coconut source)
                        _coconut_match_set_name_m2 = _coconut_match_temp_15[1]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_2 = True  #192 (line in Coconut source)
                if _coconut_match_check_2:  #192 (line in Coconut source)
                    m1 = _coconut_match_set_name_m1  #192 (line in Coconut source)
                    m2 = _coconut_match_set_name_m2  #192 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #192 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([m1, m2] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #192 (line in Coconut source)

                    return [m1, m2 + 1]  #192 (line in Coconut source)





        if _coconut_match_check_2 is False:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _majorBound', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)




majorUpperBound: _coconut.typing.Callable[[Version], Version] = _coconut_partial(alterVersion, _majorBound)  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)

#: wildcardUpperBound :: Version -> Version
#: -- with one more in the last place
wildcardUpperBound: _coconut.typing.Callable[[Version], Version] = _coconut_lambda_partial(alterVersion,  #201 (line in Coconut source)
    lambda ns: [*ns[:-1], ns[-1] + 1] if ns else [])  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)


def isWildcardRange(v1: Version, v2: Version) -> bool:  #206 (line in Coconut source)
    """
    isWildcardRange :: Version -> Version -> Bool
    -- whether v2 is v1 with one more in the last place
    """  #210 (line in Coconut source)
    return v1 != mkVersion([]) and wildcardUpperBound(v1) == v2  #211 (line in Coconut source)


# Going through ranges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isWildcardRange)  #206 (line in Coconut source)


if TYPE_CHECKING:  #217 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #217 (line in Coconut source)
    def _children(vr: VersionRange, func: _coconut.typing.Callable[[VersionRange], _coconut_typevar_A_0]) -> T.List[_coconut_typevar_A_0]:  #217 (line in Coconut source)

        if (_coconut.isinstance(vr, UnionVersionRanges) or _coconut.isinstance(vr, IntersectVersionRanges)):  #219 (line in Coconut source)
            a = b = _coconut_sentinel  #219 (line in Coconut source)
            return [func(a),  #220 (line in Coconut source)
                func(b)]  #221 (line in Coconut source)
        return []  #223 (line in Coconut source)


else:  #217 (line in Coconut source)
    @_coconut_match_params('1 vr, func', {"vr": 'VersionRange'})  #217 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #217 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #217 (line in Coconut source)
        if not _coconut_match_check_3:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #219 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #219 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_17  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_3 = True  #219 (line in Coconut source)
            if _coconut_match_check_3:  #219 (line in Coconut source)
                _coconut_match_check_3 = False  #219 (line in Coconut source)
                if not _coconut_match_check_3:  #219 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, UnionVersionRanges):  #219 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_16, UnionVersionRanges, 'UnionVersionRanges', 2)  #219 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #219 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_18[0]  #219 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_18[1]  #219 (line in Coconut source)
                            _coconut_match_check_3 = True  #219 (line in Coconut source)
                    if _coconut_match_check_3:  #219 (line in Coconut source)
                        a = _coconut_match_set_name_a  #219 (line in Coconut source)
                        b = _coconut_match_set_name_b  #219 (line in Coconut source)

                if not _coconut_match_check_3:  #219 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_16  #219 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, IntersectVersionRanges):  #219 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, IntersectVersionRanges, 'IntersectVersionRanges', 2)  #219 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #219 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_20[0]  #219 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_20[1]  #219 (line in Coconut source)
                            _coconut_match_check_3 = True  #219 (line in Coconut source)
                    if _coconut_match_check_3:  #219 (line in Coconut source)
                        a = _coconut_match_set_name_a  #219 (line in Coconut source)
                        b = _coconut_match_set_name_b  #219 (line in Coconut source)

            if _coconut_match_check_3:  #219 (line in Coconut source)
                func = _coconut_match_set_name_func  #219 (line in Coconut source)

                return [func(a),  #220 (line in Coconut source)
                    func(b)]  #221 (line in Coconut source)

        if not _coconut_match_check_3:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 2:  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_3 = True  #223 (line in Coconut source)
            if _coconut_match_check_3:  #223 (line in Coconut source)

                return []  #223 (line in Coconut source)



        if _coconut_match_check_3 is False:  #217 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children[A]', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)




if TYPE_CHECKING:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def mapVersionRange(func: _coconut.typing.Callable[[VersionRange], VersionRange], vr: VersionRange) -> VersionRange:  #226 (line in Coconut source)
        """
    hyloVersionRange :: (VersionRangeF VersionRange -> VersionRange)
        -> (VersionRange -> VersionRangeF VersionRange) -> VersionRange -> VersionRange
    -- (the only thing it's good for) applies func everywhere, to what a
    --  range is made of before the range itself
    """  #226 (line in Coconut source)


        if _coconut.isinstance(vr, UnionVersionRanges):  #236 (line in Coconut source)
            _coconut_case_a_2 = vr.left  #236 (line in Coconut source)
            _coconut_case_b_2 = vr.right  #236 (line in Coconut source)
            return func(  #236 (line in Coconut source)
                UnionVersionRanges(mapVersionRange(func, _coconut_case_a_2), mapVersionRange(func, _coconut_case_b_2)))  #237 (line in Coconut source)
        if _coconut.isinstance(vr, IntersectVersionRanges):  #239 (line in Coconut source)
            _coconut_case_a_3 = vr.left  #239 (line in Coconut source)
            _coconut_case_b_3 = vr.right  #239 (line in Coconut source)
            return func(  #239 (line in Coconut source)
                IntersectVersionRanges(mapVersionRange(func, _coconut_case_a_3), mapVersionRange(func, _coconut_case_b_3)))  #240 (line in Coconut source)
        return func(vr)  #242 (line in Coconut source)


else:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    @_coconut_match_params('0 func, vr', {"func": '_coconut.typing.Callable[[VersionRange], VersionRange]', "vr": 'VersionRange', "return": 'VersionRange'})  #226 (line in Coconut source)
    def mapVersionRange(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """
    hyloVersionRange :: (VersionRangeF VersionRange -> VersionRange)
        -> (VersionRange -> VersionRangeF VersionRange) -> VersionRange -> VersionRange
    -- (the only thing it's good for) applies func everywhere, to what a
    --  range is made of before the range itself
    """  #226 (line in Coconut source)


        _coconut_match_check_4 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        if not _coconut_match_check_4:  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #236 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, UnionVersionRanges):  #236 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, UnionVersionRanges, 'UnionVersionRanges', 2)  #236 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #236 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_22[0]  #236 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_22[1]  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_4 = True  #236 (line in Coconut source)
            if _coconut_match_check_4:  #236 (line in Coconut source)
                func = _coconut_match_set_name_func  #236 (line in Coconut source)
                a = _coconut_match_set_name_a  #236 (line in Coconut source)
                b = _coconut_match_set_name_b  #236 (line in Coconut source)

                return _coconut_tail_call_of(func)(  #236 (line in Coconut source)
                    UnionVersionRanges(mapVersionRange(func, a), mapVersionRange(func, b)))  #237 (line in Coconut source)

        if not _coconut_match_check_4:  #239 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #239 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #239 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, IntersectVersionRanges):  #239 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, IntersectVersionRanges, 'IntersectVersionRanges', 2)  #239 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_24[0]  #239 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_24[1]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_4 = True  #239 (line in Coconut source)
            if _coconut_match_check_4:  #239 (line in Coconut source)
                func = _coconut_match_set_name_func  #239 (line in Coconut source)
                a = _coconut_match_set_name_a  #239 (line in Coconut source)
                b = _coconut_match_set_name_b  #239 (line in Coconut source)

                return _coconut_tail_call_of(func)(  #239 (line in Coconut source)
                    IntersectVersionRanges(mapVersionRange(func, a), mapVersionRange(func, b)))  #240 (line in Coconut source)

        if not _coconut_match_check_4:  #242 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("vr" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #242 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("vr")  #242 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_25  #242 (line in Coconut source)
                _coconut_match_set_name_vr = _coconut_match_temp_26  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_4 = True  #242 (line in Coconut source)
            if _coconut_match_check_4:  #242 (line in Coconut source)
                func = _coconut_match_set_name_func  #242 (line in Coconut source)
                vr = _coconut_match_set_name_vr  #242 (line in Coconut source)

                return _coconut_tail_call_of(func)(vr)  #242 (line in Coconut source)



        if _coconut_match_check_4 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapVersionRange', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def foldVersionRange(  #245 (line in Coconut source)
    anyv: _coconut_typevar_A_1,  #246 (line in Coconut source)
    this: _coconut.typing.Callable[[Version], _coconut_typevar_A_1],  #247 (line in Coconut source)
    later: _coconut.typing.Callable[[Version], _coconut_typevar_A_1],  #248 (line in Coconut source)
    earlier: _coconut.typing.Callable[[Version], _coconut_typevar_A_1],  #249 (line in Coconut source)
    union: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_A_1], _coconut_typevar_A_1],  #250 (line in Coconut source)
    intersect: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_A_1], _coconut_typevar_A_1],  #251 (line in Coconut source)
    vr: VersionRange) -> _coconut_typevar_A_1:  #252 (line in Coconut source)
    """
    foldVersionRange :: a -> (Version -> a) -> (Version -> a) -> (Version -> a)
        -> (a -> a -> a) -> (a -> a -> a) -> VersionRange -> a
    """  #257 (line in Coconut source)
    if TYPE_CHECKING:  #259 (line in Coconut source)
        @_coconut_tco  #259 (line in Coconut source)
        def _coconut_where_fold_0(vr: VersionRange) -> _coconut_typevar_A_1:  #259 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #259 (line in Coconut source)
                if _coconut.isinstance(vr, ThisVersion) or _coconut.isinstance(vr, LaterVersion) or _coconut.isinstance(vr, OrLaterVersion) or _coconut.isinstance(vr, EarlierVersion) or _coconut.isinstance(vr, OrEarlierVersion) or _coconut.isinstance(vr, MajorBoundVersion) or _coconut.isinstance(vr, UnionVersionRanges) or _coconut.isinstance(vr, IntersectVersionRanges):  #259 (line in Coconut source)
                    pass  #259 (line in Coconut source)
                else:  #259 (line in Coconut source)
                    _coconut.match_must_be_total(vr)  #259 (line in Coconut source)
            if _coconut.isinstance(vr, ThisVersion):  #261 (line in Coconut source)
                _coconut_case_v_0 = vr.version  #261 (line in Coconut source)
                return this(_coconut_case_v_0)  #261 (line in Coconut source)
            if _coconut.isinstance(vr, LaterVersion):  #262 (line in Coconut source)
                _coconut_case_v_1 = vr.version  #262 (line in Coconut source)
                return later(_coconut_case_v_1)  #262 (line in Coconut source)
            if _coconut.isinstance(vr, OrLaterVersion):  #263 (line in Coconut source)
                _coconut_case_v_2 = vr.version  #263 (line in Coconut source)
                return union(this(_coconut_case_v_2), later(_coconut_case_v_2))  #263 (line in Coconut source)
            if _coconut.isinstance(vr, EarlierVersion):  #264 (line in Coconut source)
                _coconut_case_v_3 = vr.version  #264 (line in Coconut source)
                return earlier(_coconut_case_v_3)  #264 (line in Coconut source)
            if _coconut.isinstance(vr, OrEarlierVersion):  #265 (line in Coconut source)
                _coconut_case_v_4 = vr.version  #265 (line in Coconut source)
                return union(this(_coconut_case_v_4), earlier(_coconut_case_v_4))  #265 (line in Coconut source)
            if _coconut.isinstance(vr, MajorBoundVersion):  #266 (line in Coconut source)
                _coconut_case_v_5 = vr.version  #266 (line in Coconut source)
                return intersect(  #266 (line in Coconut source)
                    union(this(_coconut_case_v_5), later(_coconut_case_v_5)), earlier(majorUpperBound(_coconut_case_v_5)))  #267 (line in Coconut source)
            if _coconut.isinstance(vr, UnionVersionRanges):  #269 (line in Coconut source)
                _coconut_case_a_4 = vr.left  #269 (line in Coconut source)
                _coconut_case_b_4 = vr.right  #269 (line in Coconut source)
                return union(_coconut_where_fold_0(_coconut_case_a_4), _coconut_where_fold_0(_coconut_case_b_4))  #269 (line in Coconut source)
            if _coconut.isinstance(vr, IntersectVersionRanges):  #270 (line in Coconut source)
                _coconut_case_a_5 = vr.left  #270 (line in Coconut source)
                _coconut_case_b_5 = vr.right  #270 (line in Coconut source)
                return intersect(_coconut_where_fold_0(_coconut_case_a_5), _coconut_where_fold_0(_coconut_case_b_5))  #270 (line in Coconut source)


            raise _coconut.NotImplementedError  #259 (line in Coconut source)
    else:  #259 (line in Coconut source)
        @_coconut_tco  #259 (line in Coconut source)
        @_coconut_match_params('1 vr', {"vr": 'VersionRange', "return": '_coconut_typevar_A_1'}, closure={"VersionRange": lambda: VersionRange, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #259 (line in Coconut source)
        def _coconut_where_fold_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #259 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #259 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #259 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #259 (line in Coconut source)
            if not _coconut_match_check_5:  #261 (line in Coconut source)
                if _coconut_match_args_len == 1:  #261 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #261 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, ThisVersion):  #261 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, ThisVersion, 'ThisVersion', 1)  #261 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #261 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_28[0]  #261 (line in Coconut source)
                            if not _coconut_match_kwargs:  #261 (line in Coconut source)
                                _coconut_match_check_5 = True  #261 (line in Coconut source)
                if _coconut_match_check_5:  #261 (line in Coconut source)
                    v = _coconut_match_set_name_v  #261 (line in Coconut source)

                    return _coconut_tail_call_of(this)(v)  #261 (line in Coconut source)

            if not _coconut_match_check_5:  #262 (line in Coconut source)
                if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #262 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, LaterVersion):  #262 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, LaterVersion, 'LaterVersion', 1)  #262 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #262 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_30[0]  #262 (line in Coconut source)
                            if not _coconut_match_kwargs:  #262 (line in Coconut source)
                                _coconut_match_check_5 = True  #262 (line in Coconut source)
                if _coconut_match_check_5:  #262 (line in Coconut source)
                    v = _coconut_match_set_name_v  #262 (line in Coconut source)

                    return _coconut_tail_call_of(later)(v)  #262 (line in Coconut source)

            if not _coconut_match_check_5:  #263 (line in Coconut source)
                if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #263 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, OrLaterVersion):  #263 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, OrLaterVersion, 'OrLaterVersion', 1)  #263 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #263 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_32[0]  #263 (line in Coconut source)
                            if not _coconut_match_kwargs:  #263 (line in Coconut source)
                                _coconut_match_check_5 = True  #263 (line in Coconut source)
                if _coconut_match_check_5:  #263 (line in Coconut source)
                    v = _coconut_match_set_name_v  #263 (line in Coconut source)

                    return _coconut_tail_call_of(union)(this(v), later(v))  #263 (line in Coconut source)

            if not _coconut_match_check_5:  #264 (line in Coconut source)
                if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #264 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, EarlierVersion):  #264 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_33, EarlierVersion, 'EarlierVersion', 1)  #264 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #264 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_34[0]  #264 (line in Coconut source)
                            if not _coconut_match_kwargs:  #264 (line in Coconut source)
                                _coconut_match_check_5 = True  #264 (line in Coconut source)
                if _coconut_match_check_5:  #264 (line in Coconut source)
                    v = _coconut_match_set_name_v  #264 (line in Coconut source)

                    return _coconut_tail_call_of(earlier)(v)  #264 (line in Coconut source)

            if not _coconut_match_check_5:  #265 (line in Coconut source)
                if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, OrEarlierVersion):  #265 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_35, OrEarlierVersion, 'OrEarlierVersion', 1)  #265 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #265 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_36[0]  #265 (line in Coconut source)
                            if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                _coconut_match_check_5 = True  #265 (line in Coconut source)
                if _coconut_match_check_5:  #265 (line in Coconut source)
                    v = _coconut_match_set_name_v  #265 (line in Coconut source)

                    return _coconut_tail_call_of(union)(this(v), earlier(v))  #265 (line in Coconut source)

            if not _coconut_match_check_5:  #266 (line in Coconut source)
                if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0]  #266 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, MajorBoundVersion):  #266 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_37, MajorBoundVersion, 'MajorBoundVersion', 1)  #266 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #266 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_38[0]  #266 (line in Coconut source)
                            if not _coconut_match_kwargs:  #266 (line in Coconut source)
                                _coconut_match_check_5 = True  #266 (line in Coconut source)
                if _coconut_match_check_5:  #266 (line in Coconut source)
                    v = _coconut_match_set_name_v  #266 (line in Coconut source)

                    return _coconut_tail_call_of(intersect)(  #266 (line in Coconut source)
                        union(this(v), later(v)), earlier(majorUpperBound(v)))  #267 (line in Coconut source)

            if not _coconut_match_check_5:  #269 (line in Coconut source)
                if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #269 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, UnionVersionRanges):  #269 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_39, UnionVersionRanges, 'UnionVersionRanges', 2)  #269 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #269 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_40[0]  #269 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_40[1]  #269 (line in Coconut source)
                            if not _coconut_match_kwargs:  #269 (line in Coconut source)
                                _coconut_match_check_5 = True  #269 (line in Coconut source)
                if _coconut_match_check_5:  #269 (line in Coconut source)
                    a = _coconut_match_set_name_a  #269 (line in Coconut source)
                    b = _coconut_match_set_name_b  #269 (line in Coconut source)

                    return _coconut_tail_call_of(union)(_coconut_where_fold_0(a), _coconut_where_fold_0(b))  #269 (line in Coconut source)

            if not _coconut_match_check_5:  #270 (line in Coconut source)
                if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #270 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, IntersectVersionRanges):  #270 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_41, IntersectVersionRanges, 'IntersectVersionRanges', 2)  #270 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #270 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_42[0]  #270 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_42[1]  #270 (line in Coconut source)
                            if not _coconut_match_kwargs:  #270 (line in Coconut source)
                                _coconut_match_check_5 = True  #270 (line in Coconut source)
                if _coconut_match_check_5:  #270 (line in Coconut source)
                    a = _coconut_match_set_name_a  #270 (line in Coconut source)
                    b = _coconut_match_set_name_b  #270 (line in Coconut source)

                    return _coconut_tail_call_of(intersect)(_coconut_where_fold_0(a), _coconut_where_fold_0(b))  #270 (line in Coconut source)



            if _coconut_match_check_5 is False:  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def fold', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)




    return _coconut_tail_call_of(_coconut_where_fold_0)(vr)  #258 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldVersionRange)  #245 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def withinRange(v: Version, vr: VersionRange) -> bool:  #273 (line in Coconut source)
        """
    withinRange :: Version -> VersionRange -> Bool
    """  #273 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #273 (line in Coconut source)
            if _coconut.isinstance(vr, ThisVersion) or _coconut.isinstance(vr, LaterVersion) or _coconut.isinstance(vr, OrLaterVersion) or _coconut.isinstance(vr, EarlierVersion) or _coconut.isinstance(vr, OrEarlierVersion) or _coconut.isinstance(vr, MajorBoundVersion) or _coconut.isinstance(vr, UnionVersionRanges) or _coconut.isinstance(vr, IntersectVersionRanges):  #273 (line in Coconut source)
                pass  #273 (line in Coconut source)
            else:  #273 (line in Coconut source)
                _coconut.match_must_be_total(vr)  #273 (line in Coconut source)
        if _coconut.isinstance(vr, ThisVersion):  #280 (line in Coconut source)
            _coconut_case_u_0 = vr.version  #280 (line in Coconut source)
            return v == _coconut_case_u_0  #280 (line in Coconut source)
        if _coconut.isinstance(vr, LaterVersion):  #281 (line in Coconut source)
            _coconut_case_u_1 = vr.version  #281 (line in Coconut source)
            return v > _coconut_case_u_1  #281 (line in Coconut source)
        if _coconut.isinstance(vr, OrLaterVersion):  #282 (line in Coconut source)
            _coconut_case_u_2 = vr.version  #282 (line in Coconut source)
            return v >= _coconut_case_u_2  #282 (line in Coconut source)
        if _coconut.isinstance(vr, EarlierVersion):  #283 (line in Coconut source)
            _coconut_case_u_3 = vr.version  #283 (line in Coconut source)
            return v < _coconut_case_u_3  #283 (line in Coconut source)
        if _coconut.isinstance(vr, OrEarlierVersion):  #284 (line in Coconut source)
            _coconut_case_u_4 = vr.version  #284 (line in Coconut source)
            return v <= _coconut_case_u_4  #284 (line in Coconut source)
        if _coconut.isinstance(vr, MajorBoundVersion):  #285 (line in Coconut source)
            _coconut_case_u_5 = vr.version  #285 (line in Coconut source)
            return _coconut_case_u_5 <= v < majorUpperBound(_coconut_case_u_5)  #285 (line in Coconut source)
        if _coconut.isinstance(vr, UnionVersionRanges):  #286 (line in Coconut source)
            _coconut_case_a_6 = vr.left  #286 (line in Coconut source)
            _coconut_case_b_6 = vr.right  #286 (line in Coconut source)
            return withinRange(v, _coconut_case_a_6) or withinRange(v, _coconut_case_b_6)  #286 (line in Coconut source)
        if _coconut.isinstance(vr, IntersectVersionRanges):  #287 (line in Coconut source)
            _coconut_case_a_7 = vr.left  #287 (line in Coconut source)
            _coconut_case_b_7 = vr.right  #287 (line in Coconut source)
            return withinRange(v, _coconut_case_a_7) and withinRange(v, _coconut_case_b_7)  #287 (line in Coconut source)


        raise _coconut.NotImplementedError  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    @_coconut_match_params('2 v, vr', {"v": 'Version', "vr": 'VersionRange', "return": 'bool'})  #273 (line in Coconut source)
    def withinRange(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """
    withinRange :: Version -> VersionRange -> Bool
    """  #273 (line in Coconut source)
        while True:  #273 (line in Coconut source)


            _coconut_match_check_6 = False  # type: _coconut.bool  #273 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
            if not _coconut_match_check_6:  #280 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #280 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1]  #280 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, ThisVersion):  #280 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_43, ThisVersion, 'ThisVersion', 1)  #280 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #280 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_44[0]  #280 (line in Coconut source)
                            if not _coconut_match_kwargs:  #280 (line in Coconut source)
                                _coconut_match_check_6 = True  #280 (line in Coconut source)
                if _coconut_match_check_6:  #280 (line in Coconut source)
                    v = _coconut_match_set_name_v  #280 (line in Coconut source)
                    u = _coconut_match_set_name_u  #280 (line in Coconut source)

                    return v == u  #280 (line in Coconut source)

            if not _coconut_match_check_6:  #281 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #281 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #281 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1]  #281 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, LaterVersion):  #281 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_45, LaterVersion, 'LaterVersion', 1)  #281 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #281 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_46[0]  #281 (line in Coconut source)
                            if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                _coconut_match_check_6 = True  #281 (line in Coconut source)
                if _coconut_match_check_6:  #281 (line in Coconut source)
                    v = _coconut_match_set_name_v  #281 (line in Coconut source)
                    u = _coconut_match_set_name_u  #281 (line in Coconut source)

                    return v > u  #281 (line in Coconut source)

            if not _coconut_match_check_6:  #282 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #282 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #282 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1]  #282 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, OrLaterVersion):  #282 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_47, OrLaterVersion, 'OrLaterVersion', 1)  #282 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #282 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_48[0]  #282 (line in Coconut source)
                            if not _coconut_match_kwargs:  #282 (line in Coconut source)
                                _coconut_match_check_6 = True  #282 (line in Coconut source)
                if _coconut_match_check_6:  #282 (line in Coconut source)
                    v = _coconut_match_set_name_v  #282 (line in Coconut source)
                    u = _coconut_match_set_name_u  #282 (line in Coconut source)

                    return v >= u  #282 (line in Coconut source)

            if not _coconut_match_check_6:  #283 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #283 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #283 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1]  #283 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, EarlierVersion):  #283 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_49, EarlierVersion, 'EarlierVersion', 1)  #283 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #283 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_50[0]  #283 (line in Coconut source)
                            if not _coconut_match_kwargs:  #283 (line in Coconut source)
                                _coconut_match_check_6 = True  #283 (line in Coconut source)
                if _coconut_match_check_6:  #283 (line in Coconut source)
                    v = _coconut_match_set_name_v  #283 (line in Coconut source)
                    u = _coconut_match_set_name_u  #283 (line in Coconut source)

                    return v < u  #283 (line in Coconut source)

            if not _coconut_match_check_6:  #284 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #284 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #284 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1]  #284 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, OrEarlierVersion):  #284 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_data_fields(_coconut_match_temp_51, OrEarlierVersion, 'OrEarlierVersion', 1)  #284 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #284 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_52[0]  #284 (line in Coconut source)
                            if not _coconut_match_kwargs:  #284 (line in Coconut source)
                                _coconut_match_check_6 = True  #284 (line in Coconut source)
                if _coconut_match_check_6:  #284 (line in Coconut source)
                    v = _coconut_match_set_name_v  #284 (line in Coconut source)
                    u = _coconut_match_set_name_u  #284 (line in Coconut source)

                    return v <= u  #284 (line in Coconut source)

            if not _coconut_match_check_6:  #285 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #285 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #285 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[1]  #285 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, MajorBoundVersion):  #285 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_53, MajorBoundVersion, 'MajorBoundVersion', 1)  #285 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #285 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_54[0]  #285 (line in Coconut source)
                            if not _coconut_match_kwargs:  #285 (line in Coconut source)
                                _coconut_match_check_6 = True  #285 (line in Coconut source)
                if _coconut_match_check_6:  #285 (line in Coconut source)
                    v = _coconut_match_set_name_v  #285 (line in Coconut source)
                    u = _coconut_match_set_name_u  #285 (line in Coconut source)

                    return u <= v < majorUpperBound(u)  #285 (line in Coconut source)

            if not _coconut_match_check_6:  #286 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #286 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #286 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1]  #286 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_55, UnionVersionRanges):  #286 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_55, UnionVersionRanges, 'UnionVersionRanges', 2)  #286 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #286 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_56[0]  #286 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_56[1]  #286 (line in Coconut source)
                            if not _coconut_match_kwargs:  #286 (line in Coconut source)
                                _coconut_match_check_6 = True  #286 (line in Coconut source)
                if _coconut_match_check_6:  #286 (line in Coconut source)
                    v = _coconut_match_set_name_v  #286 (line in Coconut source)
                    a = _coconut_match_set_name_a  #286 (line in Coconut source)
                    b = _coconut_match_set_name_b  #286 (line in Coconut source)

                    if TYPE_CHECKING:  #286 (line in Coconut source)
                        return withinRange(v, a) or withinRange(v, b)  #286 (line in Coconut source)
                    else:  #286 (line in Coconut source)
                        _coconut_tail_operand_0 = withinRange(v, a)  #286 (line in Coconut source)
                        if _coconut_tail_operand_0:  #286 (line in Coconut source)
                            return _coconut_tail_operand_0  #286 (line in Coconut source)
                        try:  #286 (line in Coconut source)
                            _coconut_tre_check_0 = withinRange is _coconut_recursive_func_0  #286 (line in Coconut source)
                        except _coconut.NameError:  #286 (line in Coconut source)
                            _coconut_tre_check_0 = False  #286 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #286 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (v, b,), {}  #286 (line in Coconut source)
                            continue  #286 (line in Coconut source)
                        else:  #286 (line in Coconut source)
                            return _coconut_tail_call_of(withinRange)(v, b)  #286 (line in Coconut source)


            if not _coconut_match_check_6:  #287 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #287 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #287 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1]  #287 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, IntersectVersionRanges):  #287 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_57, IntersectVersionRanges, 'IntersectVersionRanges', 2)  #287 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #287 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_58[0]  #287 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_58[1]  #287 (line in Coconut source)
                            if not _coconut_match_kwargs:  #287 (line in Coconut source)
                                _coconut_match_check_6 = True  #287 (line in Coconut source)
                if _coconut_match_check_6:  #287 (line in Coconut source)
                    v = _coconut_match_set_name_v  #287 (line in Coconut source)
                    a = _coconut_match_set_name_a  #287 (line in Coconut source)
                    b = _coconut_match_set_name_b  #287 (line in Coconut source)

                    if TYPE_CHECKING:  #287 (line in Coconut source)
                        return withinRange(v, a) and withinRange(v, b)  #287 (line in Coconut source)
                    else:  #287 (line in Coconut source)
                        _coconut_tail_operand_0 = withinRange(v, a)  #287 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #287 (line in Coconut source)
                            return _coconut_tail_operand_0  #287 (line in Coconut source)
                        try:  #287 (line in Coconut source)
                            _coconut_tre_check_0 = withinRange is _coconut_recursive_func_0  #287 (line in Coconut source)
                        except _coconut.NameError:  #287 (line in Coconut source)
                            _coconut_tre_check_0 = False  #287 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #287 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (v, b,), {}  #287 (line in Coconut source)
                            continue  #287 (line in Coconut source)
                        else:  #287 (line in Coconut source)
                            return _coconut_tail_call_of(withinRange)(v, b)  #287 (line in Coconut source)




            if _coconut_match_check_6 is False:  #273 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def withinRange', _coconut_match_args, _coconut_match_kwargs)  #273 (line in Coconut source)
            return None  #273 (line in Coconut source)

    _coconut_recursive_func_0 = withinRange  #273 (line in Coconut source)



if TYPE_CHECKING:  #290 (line in Coconut source)
    def _joined(vr: VersionRange) -> VersionRange:  #290 (line in Coconut source)

        _coconut_case_item_0 = vr  #292 (line in Coconut source)
        if _coconut.bool():  #293 (line in Coconut source)
            _coconut_case_v_6 = _coconut_case_u_6 = _coconut_sentinel  #292 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_0, UnionVersionRanges) and _coconut.isinstance(_coconut_case_item_0.left, ThisVersion) and _coconut.isinstance(_coconut_case_item_0.right, LaterVersion) or  #293 (line in Coconut source)
                _coconut.isinstance(_coconut_case_item_0, UnionVersionRanges) and _coconut.isinstance(_coconut_case_item_0.left, LaterVersion) and _coconut.isinstance(_coconut_case_item_0.right, ThisVersion))  #294 (line in Coconut source)
            if _coconut_case_v_6 == _coconut_case_u_6:  #296 (line in Coconut source)
                return OrLaterVersion(_coconut_case_v_6)  #296 (line in Coconut source)
        _coconut_case_item_1 = vr  #297 (line in Coconut source)
        if _coconut.bool():  #298 (line in Coconut source)
            _coconut_case_v_7 = _coconut_case_u_7 = _coconut_sentinel  #297 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_1, UnionVersionRanges) and _coconut.isinstance(_coconut_case_item_1.left, ThisVersion) and _coconut.isinstance(_coconut_case_item_1.right, EarlierVersion) or  #298 (line in Coconut source)
                _coconut.isinstance(_coconut_case_item_1, UnionVersionRanges) and _coconut.isinstance(_coconut_case_item_1.left, EarlierVersion) and _coconut.isinstance(_coconut_case_item_1.right, ThisVersion))  #299 (line in Coconut source)
            if _coconut_case_v_7 == _coconut_case_u_7:  #301 (line in Coconut source)
                return OrEarlierVersion(_coconut_case_v_7)  #301 (line in Coconut source)
        return vr  #302 (line in Coconut source)


else:  #290 (line in Coconut source)
    @_coconut_match_params('0 vr', {"vr": 'VersionRange', "return": 'VersionRange'})  #290 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        if not _coconut_match_check_7:  #292 (line in Coconut source)
            if _coconut_match_args_len == 1:  #292 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #292 (line in Coconut source)
                if not _coconut_match_kwargs:  #292 (line in Coconut source)
                    _coconut_match_check_7 = True  #292 (line in Coconut source)
            if _coconut_match_check_7:  #292 (line in Coconut source)
                _coconut_match_check_7 = False  #292 (line in Coconut source)
                if not _coconut_match_check_7:  #292 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, UnionVersionRanges):  #292 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_data_fields(_coconut_match_temp_59, UnionVersionRanges, 'UnionVersionRanges', 2)  #292 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #292 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_match_temp_60[0]  #292 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_60[1]  #292 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_61, ThisVersion)) and (_coconut.isinstance(_coconut_match_temp_62, LaterVersion)):  #292 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_61, ThisVersion, 'ThisVersion', 1)  #292 (line in Coconut source)
                                _coconut_match_temp_64 = _coconut_match_data_fields(_coconut_match_temp_62, LaterVersion, 'LaterVersion', 1)  #292 (line in Coconut source)
                                if (_coconut_match_temp_63 is not None) and (_coconut_match_temp_64 is not None):  #292 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_63[0]  #292 (line in Coconut source)
                                    _coconut_match_set_name_u = _coconut_match_temp_64[0]  #292 (line in Coconut source)
                                    _coconut_match_check_7 = True  #292 (line in Coconut source)
                    if _coconut_match_check_7:  #292 (line in Coconut source)
                        v = _coconut_match_set_name_v  #292 (line in Coconut source)
                        u = _coconut_match_set_name_u  #292 (line in Coconut source)

                if not _coconut_match_check_7:  #292 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_59  #292 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_65, UnionVersionRanges):  #292 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_65, UnionVersionRanges, 'UnionVersionRanges', 2)  #292 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #292 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_temp_66[0]  #292 (line in Coconut source)
                            _coconut_match_temp_68 = _coconut_match_temp_66[1]  #292 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_67, LaterVersion)) and (_coconut.isinstance(_coconut_match_temp_68, ThisVersion)):  #292 (line in Coconut source)
                                _coconut_match_temp_69 = _coconut_match_data_fields(_coconut_match_temp_67, LaterVersion, 'LaterVersion', 1)  #292 (line in Coconut source)
                                _coconut_match_temp_70 = _coconut_match_data_fields(_coconut_match_temp_68, ThisVersion, 'ThisVersion', 1)  #292 (line in Coconut source)
                                if (_coconut_match_temp_69 is not None) and (_coconut_match_temp_70 is not None):  #292 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_69[0]  #292 (line in Coconut source)
                                    _coconut_match_set_name_u = _coconut_match_temp_70[0]  #292 (line in Coconut source)
                                    _coconut_match_check_7 = True  #292 (line in Coconut source)
                    if _coconut_match_check_7:  #292 (line in Coconut source)
                        v = _coconut_match_set_name_v  #292 (line in Coconut source)
                        u = _coconut_match_set_name_u  #292 (line in Coconut source)

            if _coconut_match_check_7:  #292 (line in Coconut source)
                if v == u:  #295 (line in Coconut source)

                    return OrLaterVersion(v)  #296 (line in Coconut source)
                else:  #295 (line in Coconut source)
                    _coconut_match_check_7 = False  #292 (line in Coconut source)

        if not _coconut_match_check_7:  #297 (line in Coconut source)
            if _coconut_match_args_len == 1:  #297 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0]  #297 (line in Coconut source)
                if not _coconut_match_kwargs:  #297 (line in Coconut source)
                    _coconut_match_check_7 = True  #297 (line in Coconut source)
            if _coconut_match_check_7:  #297 (line in Coconut source)
                _coconut_match_check_7 = False  #297 (line in Coconut source)
                if not _coconut_match_check_7:  #297 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, UnionVersionRanges):  #297 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_data_fields(_coconut_match_temp_71, UnionVersionRanges, 'UnionVersionRanges', 2)  #297 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #297 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut_match_temp_72[0]  #297 (line in Coconut source)
                            _coconut_match_temp_74 = _coconut_match_temp_72[1]  #297 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_73, ThisVersion)) and (_coconut.isinstance(_coconut_match_temp_74, EarlierVersion)):  #297 (line in Coconut source)
                                _coconut_match_temp_75 = _coconut_match_data_fields(_coconut_match_temp_73, ThisVersion, 'ThisVersion', 1)  #297 (line in Coconut source)
                                _coconut_match_temp_76 = _coconut_match_data_fields(_coconut_match_temp_74, EarlierVersion, 'EarlierVersion', 1)  #297 (line in Coconut source)
                                if (_coconut_match_temp_75 is not None) and (_coconut_match_temp_76 is not None):  #297 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_75[0]  #297 (line in Coconut source)
                                    _coconut_match_set_name_u = _coconut_match_temp_76[0]  #297 (line in Coconut source)
                                    _coconut_match_check_7 = True  #297 (line in Coconut source)
                    if _coconut_match_check_7:  #297 (line in Coconut source)
                        v = _coconut_match_set_name_v  #297 (line in Coconut source)
                        u = _coconut_match_set_name_u  #297 (line in Coconut source)

                if not _coconut_match_check_7:  #297 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_temp_71  #297 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_77, UnionVersionRanges):  #297 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_data_fields(_coconut_match_temp_77, UnionVersionRanges, 'UnionVersionRanges', 2)  #297 (line in Coconut source)
                        if _coconut_match_temp_78 is not None:  #297 (line in Coconut source)
                            _coconut_match_temp_79 = _coconut_match_temp_78[0]  #297 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut_match_temp_78[1]  #297 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_79, EarlierVersion)) and (_coconut.isinstance(_coconut_match_temp_80, ThisVersion)):  #297 (line in Coconut source)
                                _coconut_match_temp_81 = _coconut_match_data_fields(_coconut_match_temp_79, EarlierVersion, 'EarlierVersion', 1)  #297 (line in Coconut source)
                                _coconut_match_temp_82 = _coconut_match_data_fields(_coconut_match_temp_80, ThisVersion, 'ThisVersion', 1)  #297 (line in Coconut source)
                                if (_coconut_match_temp_81 is not None) and (_coconut_match_temp_82 is not None):  #297 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_81[0]  #297 (line in Coconut source)
                                    _coconut_match_set_name_u = _coconut_match_temp_82[0]  #297 (line in Coconut source)
                                    _coconut_match_check_7 = True  #297 (line in Coconut source)
                    if _coconut_match_check_7:  #297 (line in Coconut source)
                        v = _coconut_match_set_name_v  #297 (line in Coconut source)
                        u = _coconut_match_set_name_u  #297 (line in Coconut source)

            if _coconut_match_check_7:  #297 (line in Coconut source)
                if v == u:  #300 (line in Coconut source)

                    return OrEarlierVersion(v)  #301 (line in Coconut source)
                else:  #300 (line in Coconut source)
                    _coconut_match_check_7 = False  #297 (line in Coconut source)

        if not _coconut_match_check_7:  #302 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("vr" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("vr")  #302 (line in Coconut source)
                _coconut_match_set_name_vr = _coconut_match_temp_83  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_7 = True  #302 (line in Coconut source)
            if _coconut_match_check_7:  #302 (line in Coconut source)
                vr = _coconut_match_set_name_vr  #302 (line in Coconut source)

                return vr  #302 (line in Coconut source)



        if _coconut_match_check_7 is False:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs)  #290 (line in Coconut source)




@_coconut_tco  #305 (line in Coconut source)
def normaliseVersionRange(vr: VersionRange) -> VersionRange:  #305 (line in Coconut source)
    """
    normaliseVersionRange :: VersionRange -> VersionRange
    -- with >=v for ==v || >v, and so on
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(mapVersionRange)(_joined, vr)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normaliseVersionRange)  #305 (line in Coconut source)


def isAnyVersionLight(vr: VersionRange) -> bool:  #313 (line in Coconut source)
    """
    isAnyVersionLight :: VersionRange -> Bool
    -- whether it's >=0 as it's written
    """  #317 (line in Coconut source)
    return vr == anyVersion  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAnyVersionLight)  #313 (line in Coconut source)


if TYPE_CHECKING:  #321 (line in Coconut source)
    @_coconut_tco  #321 (line in Coconut source)
    def hasUpperBound(vr: VersionRange) -> bool:  #321 (line in Coconut source)
        """
    hasUpperBound :: VersionRange -> Bool
    """  #321 (line in Coconut source)


        if (_coconut.isinstance(vr, LaterVersion) or _coconut.isinstance(vr, OrLaterVersion)):  #328 (line in Coconut source)
            return False  #328 (line in Coconut source)
        if _coconut.isinstance(vr, UnionVersionRanges):  #329 (line in Coconut source)
            _coconut_case_a_8 = vr.left  #329 (line in Coconut source)
            _coconut_case_b_8 = vr.right  #329 (line in Coconut source)
            return hasUpperBound(_coconut_case_a_8) and hasUpperBound(_coconut_case_b_8)  #329 (line in Coconut source)
        if _coconut.isinstance(vr, IntersectVersionRanges):  #330 (line in Coconut source)
            _coconut_case_a_9 = vr.left  #330 (line in Coconut source)
            _coconut_case_b_9 = vr.right  #330 (line in Coconut source)
            return hasUpperBound(_coconut_case_a_9) or hasUpperBound(_coconut_case_b_9)  #330 (line in Coconut source)
        return True  #331 (line in Coconut source)


else:  #321 (line in Coconut source)
    @_coconut_tco  #321 (line in Coconut source)
    @_coconut_match_params('1 vr', {"vr": 'VersionRange', "return": 'bool'})  #321 (line in Coconut source)
    def hasUpperBound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #321 (line in Coconut source)
        """
    hasUpperBound :: VersionRange -> Bool
    """  #321 (line in Coconut source)
        while True:  #321 (line in Coconut source)


            _coconut_match_check_8 = False  # type: _coconut.bool  #321 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #321 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #321 (line in Coconut source)
            if not _coconut_match_check_8:  #328 (line in Coconut source)
                if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[0]  #328 (line in Coconut source)
                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                        _coconut_match_check_8 = True  #328 (line in Coconut source)
                if _coconut_match_check_8:  #328 (line in Coconut source)
                    _coconut_match_check_8 = False  #328 (line in Coconut source)
                    if not _coconut_match_check_8:  #328 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_84, LaterVersion):  #328 (line in Coconut source)
                            _coconut_match_temp_85 = _coconut_match_data_fields(_coconut_match_temp_84, LaterVersion, 'LaterVersion', 1)  #328 (line in Coconut source)
                            if _coconut_match_temp_85 is not None:  #328 (line in Coconut source)
                                _coconut_match_check_8 = True  #328 (line in Coconut source)

                    if not _coconut_match_check_8:  #328 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_temp_84  #328 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_86, OrLaterVersion):  #328 (line in Coconut source)
                            _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_86, OrLaterVersion, 'OrLaterVersion', 1)  #328 (line in Coconut source)
                            if _coconut_match_temp_87 is not None:  #328 (line in Coconut source)
                                _coconut_match_check_8 = True  #328 (line in Coconut source)

                if _coconut_match_check_8:  #328 (line in Coconut source)

                    return False  #328 (line in Coconut source)

            if not _coconut_match_check_8:  #329 (line in Coconut source)
                if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0]  #329 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_88, UnionVersionRanges):  #329 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut_match_data_fields(_coconut_match_temp_88, UnionVersionRanges, 'UnionVersionRanges', 2)  #329 (line in Coconut source)
                        if _coconut_match_temp_89 is not None:  #329 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_89[0]  #329 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_89[1]  #329 (line in Coconut source)
                            if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                _coconut_match_check_8 = True  #329 (line in Coconut source)
                if _coconut_match_check_8:  #329 (line in Coconut source)
                    a = _coconut_match_set_name_a  #329 (line in Coconut source)
                    b = _coconut_match_set_name_b  #329 (line in Coconut source)

                    if TYPE_CHECKING:  #329 (line in Coconut source)
                        return hasUpperBound(a) and hasUpperBound(b)  #329 (line in Coconut source)
                    else:  #329 (line in Coconut source)
                        _coconut_tail_operand_1 = hasUpperBound(a)  #329 (line in Coconut source)
                        if not _coconut_tail_operand_1:  #329 (line in Coconut source)
                            return _coconut_tail_operand_1  #329 (line in Coconut source)
                        try:  #329 (line in Coconut source)
                            _coconut_tre_check_0 = hasUpperBound is _coconut_recursive_func_1  #329 (line in Coconut source)
                        except _coconut.NameError:  #329 (line in Coconut source)
                            _coconut_tre_check_0 = False  #329 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #329 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #329 (line in Coconut source)
                            continue  #329 (line in Coconut source)
                        else:  #329 (line in Coconut source)
                            return _coconut_tail_call_of(hasUpperBound)(b)  #329 (line in Coconut source)


            if not _coconut_match_check_8:  #330 (line in Coconut source)
                if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[0]  #330 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_90, IntersectVersionRanges):  #330 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_data_fields(_coconut_match_temp_90, IntersectVersionRanges, 'IntersectVersionRanges', 2)  #330 (line in Coconut source)
                        if _coconut_match_temp_91 is not None:  #330 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_91[0]  #330 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_91[1]  #330 (line in Coconut source)
                            if not _coconut_match_kwargs:  #330 (line in Coconut source)
                                _coconut_match_check_8 = True  #330 (line in Coconut source)
                if _coconut_match_check_8:  #330 (line in Coconut source)
                    a = _coconut_match_set_name_a  #330 (line in Coconut source)
                    b = _coconut_match_set_name_b  #330 (line in Coconut source)

                    if TYPE_CHECKING:  #330 (line in Coconut source)
                        return hasUpperBound(a) or hasUpperBound(b)  #330 (line in Coconut source)
                    else:  #330 (line in Coconut source)
                        _coconut_tail_operand_1 = hasUpperBound(a)  #330 (line in Coconut source)
                        if _coconut_tail_operand_1:  #330 (line in Coconut source)
                            return _coconut_tail_operand_1  #330 (line in Coconut source)
                        try:  #330 (line in Coconut source)
                            _coconut_tre_check_0 = hasUpperBound is _coconut_recursive_func_1  #330 (line in Coconut source)
                        except _coconut.NameError:  #330 (line in Coconut source)
                            _coconut_tre_check_0 = False  #330 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #330 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #330 (line in Coconut source)
                            continue  #330 (line in Coconut source)
                        else:  #330 (line in Coconut source)
                            return _coconut_tail_call_of(hasUpperBound)(b)  #330 (line in Coconut source)


            if not _coconut_match_check_8:  #331 (line in Coconut source)
                if _coconut_match_args_len == 1:  #331 (line in Coconut source)
                    if not _coconut_match_kwargs:  #331 (line in Coconut source)
                        _coconut_match_check_8 = True  #331 (line in Coconut source)
                if _coconut_match_check_8:  #331 (line in Coconut source)

                    return True  #331 (line in Coconut source)



            if _coconut_match_check_8 is False:  #321 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def hasUpperBound', _coconut_match_args, _coconut_match_kwargs)  #321 (line in Coconut source)
            return None  #321 (line in Coconut source)

    _coconut_recursive_func_1 = hasUpperBound  #321 (line in Coconut source)



if TYPE_CHECKING:  #334 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    def hasLowerBound(vr: VersionRange) -> bool:  #334 (line in Coconut source)
        """
    hasLowerBound :: VersionRange -> Bool
    """  #334 (line in Coconut source)


        if (_coconut.isinstance(vr, EarlierVersion) or _coconut.isinstance(vr, OrEarlierVersion)):  #341 (line in Coconut source)
            return False  #341 (line in Coconut source)
        if _coconut.isinstance(vr, UnionVersionRanges):  #342 (line in Coconut source)
            _coconut_case_a_10 = vr.left  #342 (line in Coconut source)
            _coconut_case_b_10 = vr.right  #342 (line in Coconut source)
            return hasLowerBound(_coconut_case_a_10) and hasLowerBound(_coconut_case_b_10)  #342 (line in Coconut source)
        if _coconut.isinstance(vr, IntersectVersionRanges):  #343 (line in Coconut source)
            _coconut_case_a_11 = vr.left  #343 (line in Coconut source)
            _coconut_case_b_11 = vr.right  #343 (line in Coconut source)
            return hasLowerBound(_coconut_case_a_11) or hasLowerBound(_coconut_case_b_11)  #343 (line in Coconut source)
        return True  #344 (line in Coconut source)


else:  #334 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    @_coconut_match_params('1 vr', {"vr": 'VersionRange', "return": 'bool'})  #334 (line in Coconut source)
    def hasLowerBound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)
        """
    hasLowerBound :: VersionRange -> Bool
    """  #334 (line in Coconut source)
        while True:  #334 (line in Coconut source)


            _coconut_match_check_9 = False  # type: _coconut.bool  #334 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #334 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
            if not _coconut_match_check_9:  #341 (line in Coconut source)
                if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0]  #341 (line in Coconut source)
                    if not _coconut_match_kwargs:  #341 (line in Coconut source)
                        _coconut_match_check_9 = True  #341 (line in Coconut source)
                if _coconut_match_check_9:  #341 (line in Coconut source)
                    _coconut_match_check_9 = False  #341 (line in Coconut source)
                    if not _coconut_match_check_9:  #341 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_92, EarlierVersion):  #341 (line in Coconut source)
                            _coconut_match_temp_93 = _coconut_match_data_fields(_coconut_match_temp_92, EarlierVersion, 'EarlierVersion', 1)  #341 (line in Coconut source)
                            if _coconut_match_temp_93 is not None:  #341 (line in Coconut source)
                                _coconut_match_check_9 = True  #341 (line in Coconut source)

                    if not _coconut_match_check_9:  #341 (line in Coconut source)
                        _coconut_match_temp_94 = _coconut_match_temp_92  #341 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_94, OrEarlierVersion):  #341 (line in Coconut source)
                            _coconut_match_temp_95 = _coconut_match_data_fields(_coconut_match_temp_94, OrEarlierVersion, 'OrEarlierVersion', 1)  #341 (line in Coconut source)
                            if _coconut_match_temp_95 is not None:  #341 (line in Coconut source)
                                _coconut_match_check_9 = True  #341 (line in Coconut source)

                if _coconut_match_check_9:  #341 (line in Coconut source)

                    return False  #341 (line in Coconut source)

            if not _coconut_match_check_9:  #342 (line in Coconut source)
                if _coconut_match_args_len == 1:  #342 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[0]  #342 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_96, UnionVersionRanges):  #342 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_data_fields(_coconut_match_temp_96, UnionVersionRanges, 'UnionVersionRanges', 2)  #342 (line in Coconut source)
                        if _coconut_match_temp_97 is not None:  #342 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_97[0]  #342 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_97[1]  #342 (line in Coconut source)
                            if not _coconut_match_kwargs:  #342 (line in Coconut source)
                                _coconut_match_check_9 = True  #342 (line in Coconut source)
                if _coconut_match_check_9:  #342 (line in Coconut source)
                    a = _coconut_match_set_name_a  #342 (line in Coconut source)
                    b = _coconut_match_set_name_b  #342 (line in Coconut source)

                    if TYPE_CHECKING:  #342 (line in Coconut source)
                        return hasLowerBound(a) and hasLowerBound(b)  #342 (line in Coconut source)
                    else:  #342 (line in Coconut source)
                        _coconut_tail_operand_2 = hasLowerBound(a)  #342 (line in Coconut source)
                        if not _coconut_tail_operand_2:  #342 (line in Coconut source)
                            return _coconut_tail_operand_2  #342 (line in Coconut source)
                        try:  #342 (line in Coconut source)
                            _coconut_tre_check_0 = hasLowerBound is _coconut_recursive_func_2  #342 (line in Coconut source)
                        except _coconut.NameError:  #342 (line in Coconut source)
                            _coconut_tre_check_0 = False  #342 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #342 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #342 (line in Coconut source)
                            continue  #342 (line in Coconut source)
                        else:  #342 (line in Coconut source)
                            return _coconut_tail_call_of(hasLowerBound)(b)  #342 (line in Coconut source)


            if not _coconut_match_check_9:  #343 (line in Coconut source)
                if _coconut_match_args_len == 1:  #343 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[0]  #343 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_98, IntersectVersionRanges):  #343 (line in Coconut source)
                        _coconut_match_temp_99 = _coconut_match_data_fields(_coconut_match_temp_98, IntersectVersionRanges, 'IntersectVersionRanges', 2)  #343 (line in Coconut source)
                        if _coconut_match_temp_99 is not None:  #343 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_99[0]  #343 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_99[1]  #343 (line in Coconut source)
                            if not _coconut_match_kwargs:  #343 (line in Coconut source)
                                _coconut_match_check_9 = True  #343 (line in Coconut source)
                if _coconut_match_check_9:  #343 (line in Coconut source)
                    a = _coconut_match_set_name_a  #343 (line in Coconut source)
                    b = _coconut_match_set_name_b  #343 (line in Coconut source)

                    if TYPE_CHECKING:  #343 (line in Coconut source)
                        return hasLowerBound(a) or hasLowerBound(b)  #343 (line in Coconut source)
                    else:  #343 (line in Coconut source)
                        _coconut_tail_operand_2 = hasLowerBound(a)  #343 (line in Coconut source)
                        if _coconut_tail_operand_2:  #343 (line in Coconut source)
                            return _coconut_tail_operand_2  #343 (line in Coconut source)
                        try:  #343 (line in Coconut source)
                            _coconut_tre_check_0 = hasLowerBound is _coconut_recursive_func_2  #343 (line in Coconut source)
                        except _coconut.NameError:  #343 (line in Coconut source)
                            _coconut_tre_check_0 = False  #343 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #343 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #343 (line in Coconut source)
                            continue  #343 (line in Coconut source)
                        else:  #343 (line in Coconut source)
                            return _coconut_tail_call_of(hasLowerBound)(b)  #343 (line in Coconut source)


            if not _coconut_match_check_9:  #344 (line in Coconut source)
                if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                        _coconut_match_check_9 = True  #344 (line in Coconut source)
                if _coconut_match_check_9:  #344 (line in Coconut source)

                    return True  #344 (line in Coconut source)



            if _coconut_match_check_9 is False:  #334 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def hasLowerBound', _coconut_match_args, _coconut_match_kwargs)  #334 (line in Coconut source)
            return None  #334 (line in Coconut source)

    _coconut_recursive_func_2 = hasLowerBound  #334 (line in Coconut source)



def _anywhere(pred: _coconut.typing.Callable[[VersionRange], bool], vr: VersionRange) -> bool:  #347 (line in Coconut source)
    return pred(vr) or any(_children(vr, _coconut_partial(_anywhere, pred)))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_anywhere)  #347 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def hasLEUpperBound(vr: VersionRange) -> bool:  #351 (line in Coconut source)
    """
    hasLEUpperBound :: VersionRange -> Bool
    -- whether there's a <= in it
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(_anywhere)((_coconut_complex_partial(isinstance, {1: OrEarlierVersion}, 2, ())), vr)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasLEUpperBound)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def hasGTLowerBound(vr: VersionRange) -> bool:  #359 (line in Coconut source)
    """
    hasGTLowerBound :: VersionRange -> Bool
    -- whether there's a > in it
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(_anywhere)((_coconut_complex_partial(isinstance, {1: LaterVersion}, 2, ())), vr)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasGTLowerBound)  #359 (line in Coconut source)


if TYPE_CHECKING:  #367 (line in Coconut source)
    def _trailingZero(vr: VersionRange) -> bool:  #367 (line in Coconut source)

        if (_coconut.isinstance(vr, EarlierVersion) or _coconut.isinstance(vr, OrEarlierVersion)):  #369 (line in Coconut source)
            v = _coconut_sentinel  #369 (line in Coconut source)
            return (v != version0 and versionNumbers(v)[-1:] == [0,])  #370 (line in Coconut source)
        return False  #372 (line in Coconut source)


else:  #367 (line in Coconut source)
    @_coconut_match_params('1 vr', {"vr": 'VersionRange', "return": 'bool'})  #367 (line in Coconut source)
    def _trailingZero(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #367 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #367 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #367 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #367 (line in Coconut source)
        if not _coconut_match_check_10:  #369 (line in Coconut source)
            if _coconut_match_args_len == 1:  #369 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0]  #369 (line in Coconut source)
                if not _coconut_match_kwargs:  #369 (line in Coconut source)
                    _coconut_match_check_10 = True  #369 (line in Coconut source)
            if _coconut_match_check_10:  #369 (line in Coconut source)
                _coconut_match_check_10 = False  #369 (line in Coconut source)
                if not _coconut_match_check_10:  #369 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_100, EarlierVersion):  #369 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_match_data_fields(_coconut_match_temp_100, EarlierVersion, 'EarlierVersion', 1)  #369 (line in Coconut source)
                        if _coconut_match_temp_101 is not None:  #369 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_101[0]  #369 (line in Coconut source)
                            _coconut_match_check_10 = True  #369 (line in Coconut source)
                    if _coconut_match_check_10:  #369 (line in Coconut source)
                        v = _coconut_match_set_name_v  #369 (line in Coconut source)

                if not _coconut_match_check_10:  #369 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_temp_100  #369 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_102, OrEarlierVersion):  #369 (line in Coconut source)
                        _coconut_match_temp_103 = _coconut_match_data_fields(_coconut_match_temp_102, OrEarlierVersion, 'OrEarlierVersion', 1)  #369 (line in Coconut source)
                        if _coconut_match_temp_103 is not None:  #369 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_103[0]  #369 (line in Coconut source)
                            _coconut_match_check_10 = True  #369 (line in Coconut source)
                    if _coconut_match_check_10:  #369 (line in Coconut source)
                        v = _coconut_match_set_name_v  #369 (line in Coconut source)

            if _coconut_match_check_10:  #369 (line in Coconut source)

                return (v != version0 and versionNumbers(v)[-1:] == [0,])  #370 (line in Coconut source)

        if not _coconut_match_check_10:  #372 (line in Coconut source)
            if _coconut_match_args_len == 1:  #372 (line in Coconut source)
                if not _coconut_match_kwargs:  #372 (line in Coconut source)
                    _coconut_match_check_10 = True  #372 (line in Coconut source)
            if _coconut_match_check_10:  #372 (line in Coconut source)

                return False  #372 (line in Coconut source)



        if _coconut_match_check_10 is False:  #367 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _trailingZero', _coconut_match_args, _coconut_match_kwargs)  #367 (line in Coconut source)




@_coconut_tco  #375 (line in Coconut source)
def hasTrailingZeroUpperBound(vr: VersionRange) -> bool:  #375 (line in Coconut source)
    """
    hasTrailingZeroUpperBound :: VersionRange -> Bool
    -- whether there's something like <1.2.0 in it
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(_anywhere)(_trailingZero, vr)  #380 (line in Coconut source)


# Parsing ranges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasTrailingZeroUpperBound)  #375 (line in Coconut source)


def versionRangeParser(  #386 (line in Coconut source)
    digitParser: ParsecParser[int],  #387 (line in Coconut source)
    csv: CabalSpecVersion  #388 (line in Coconut source)
    ) -> ParsecParser[VersionRange]:  #389 (line in Coconut source)
    """
    versionRangeParser :: CabalParsing m => m Int -> CabalSpecVersion -> m VersionRange
    """  #392 (line in Coconut source)
    plain = sepBy1(digitParser, char(".")).__fmap__(mkVersion)  #393 (line in Coconut source)

    @_coconut_tco  #395 (line in Coconut source)
    def wild_or_more(acc: _coconut.typing.Sequence[int]) -> ParsecParser[(_coconut.typing.Tuple[bool, Version])]:  #395 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2a_U3e))(char("."), ((_coconut_op_U3c_U7c_U3e)(  #396 (line in Coconut source)
                ((bind)(digitParser, (lambda n: ver_loop([*acc, n])))),  #397 (line in Coconut source)
                char("*").__fmap__(const((True, mkVersion(acc)))))))  #398 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(wild_or_more, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "ParsecParser": lambda: ParsecParser, "bool": lambda: bool, "Version": lambda: Version})  #395 (line in Coconut source)


    @_coconut_tco  #402 (line in Coconut source)
    def ver_loop(acc: _coconut.typing.Sequence[int]) -> ParsecParser[(_coconut.typing.Tuple[bool, Version])]:  #402 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(wild_or_more(acc), _tags.__fmap__(const((False, mkVersion(acc)))))  #403 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ver_loop, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "ParsecParser": lambda: ParsecParser, "bool": lambda: bool, "Version": lambda: Version})  #402 (line in Coconut source)


    ver_or_wild = (bind)(digitParser, (lambda n: ver_loop([n,])))  #406 (line in Coconut source)
    version_set = ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #407 (line in Coconut source)
        char("{"), spaces), sepBy1((_coconut_op_U3c_U2a)(plain, spaces), (_coconut_op_U2a_U3e)(char(","), spaces))), char("}")))  #408 (line in Coconut source)

    @_coconut_tco  #411 (line in Coconut source)
    def checked(ok: bool, warning: ParsecParser[Unit]) -> ParsecParser[Unit]:  #411 (line in Coconut source)
        if ok:  #412 (line in Coconut source)
            return _coconut_tail_call_of(pure)(())  #412 (line in Coconut source)
        return warning  #412 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked, None, lambda: {"bool": lambda: bool, "ParsecParser": lambda: ParsecParser, "Unit": lambda: Unit})  #411 (line in Coconut source)


    check_op = checked(  #415 (line in Coconut source)
        csv >= CabalSpecV1_8(),  #416 (line in Coconut source)
        parsecWarning(  #417 (line in Coconut source)
            PWTVersionOperator(),  #418 (line in Coconut source)
            "version operators used. To use version operators the package needs to "  #419 (line in Coconut source)
            + "specify at least 'cabal-version: >= 1.8'."))  #420 (line in Coconut source)

    @_coconut_tco  #424 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #424 (line in Coconut source)
    def equal_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #424 (line in Coconut source)
        if TYPE_CHECKING:  #424 (line in Coconut source)
            _coconut_match_set_name_wild = _coconut.unmatched  #424 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #424 (line in Coconut source)
            wild = _coconut.unmatched  #434 (line in Coconut source)
            v = _coconut.unmatched  #434 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #434 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #424 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #424 (line in Coconut source)
            raise _coconut_FunctionMatchError('def equal_to((wild, v))', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)
        _coconut_match_temp_104 = _coconut_match_args[0]  #424 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_104, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_104, _coconut.list) or _coconut.isinstance(_coconut_match_temp_104, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_104, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_104) == 2)):  #424 (line in Coconut source)
            raise _coconut_FunctionMatchError('def equal_to((wild, v))', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)
        _coconut_match_set_name_wild = _coconut_match_temp_104[0]  #424 (line in Coconut source)
        _coconut_match_set_name_v = _coconut_match_temp_104[1]  #424 (line in Coconut source)
        if _coconut_match_kwargs:  #424 (line in Coconut source)
            raise _coconut_FunctionMatchError('def equal_to((wild, v))', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)
        wild = _coconut_match_set_name_wild  #424 (line in Coconut source)
        v = _coconut_match_set_name_v  #424 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_104, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_104, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_104, _coconut.str_like_types)):  #424 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def equal_to((wild, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #424 (line in Coconut source)

        if wild:  #434 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U2a_U3e))(checked(  #425 (line in Coconut source)
                    csv >= CabalSpecV1_6(),  #426 (line in Coconut source)
                    parsecWarning(  #427 (line in Coconut source)
                        PWTVersionWildcard(),  #428 (line in Coconut source)
                        "Wildcard syntax used. To use version wildcards the package needs to "  #429 (line in Coconut source)
                        + "specify at least 'cabal-version: >= 1.6'.")),  #430 (line in Coconut source)
                pure(withinVersion(v)))  #433 (line in Coconut source)
        return _coconut_tail_call_of(pure)(thisVersion(v))  #435 (line in Coconut source)

    if TYPE_CHECKING:  #424 (line in Coconut source)
        @_coconut_match_signature(equal_to)  # type: ignore  #424 (line in Coconut source)
        def equal_to(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #424 (line in Coconut source)


    if TYPE_CHECKING:  #438 (line in Coconut source)
        @_coconut_tco  #438 (line in Coconut source)
        def major_bound(found: (_coconut.typing.Tuple[bool, Version])) -> ParsecParser[VersionRange]:  #438 (line in Coconut source)

            _coconut.must_not_be_text(_coconut.matched_text((found,)))  #440 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #440 (line in Coconut source)
                _coconut_case_item_2 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #440 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.bool) and _coconut_case_item_2 is True  #440 (line in Coconut source)
                return unexpected("wild-card version after ^>= operator")  #440 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((found,)))  #441 (line in Coconut source)
            _coconut_case_item_3 = found  #441 (line in Coconut source)
            if _coconut.bool():  #441 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #441 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_3) == 2  #441 (line in Coconut source)
                _coconut_case_v_8 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #441 (line in Coconut source)
                if csv >= CabalSpecV2_0():  #441 (line in Coconut source)
                    return pure(majorBoundVersion(_coconut_case_v_8))  #441 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((found,)))  #442 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2:  #442 (line in Coconut source)
                _coconut_case_v_9 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #442 (line in Coconut source)
                return unexpected(  #442 (line in Coconut source)
                    "major bounded version syntax (caret, ^>=) used. "  #443 (line in Coconut source)
                    + "To use this syntax the package need to specify at least 'cabal-version: 2.0'. "  #444 (line in Coconut source)
                    + "Alternatively, if broader compatibility is important then use: "  #445 (line in Coconut source)
                    + prettyShow(  #446 (line in Coconut source)
                        intersectVersionRanges(  #447 (line in Coconut source)
                            OrLaterVersion(_coconut_case_v_9), EarlierVersion(majorUpperBound(_coconut_case_v_9)))))  #448 (line in Coconut source)

            raise _coconut.NotImplementedError  #438 (line in Coconut source)
    else:  #438 (line in Coconut source)
        @_coconut_tco  #438 (line in Coconut source)
        @_coconut_match_params('1 found', {"found": '(_coconut.typing.Tuple[bool, Version])', "return": 'ParsecParser[VersionRange]'}, closure={"_coconut": lambda: _coconut, "bool": lambda: bool, "Version": lambda: Version, "ParsecParser": lambda: ParsecParser, "VersionRange": lambda: VersionRange})  #438 (line in Coconut source)
        def major_bound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #438 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #438 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #438 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #438 (line in Coconut source)
            if not _coconut_match_check_11:  #440 (line in Coconut source)
                if not TYPE_CHECKING:  #440 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #440 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #440 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #440 (line in Coconut source)
                        _coconut_match_temp_105 = _coconut_match_args[0]  #440 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_105, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_105, _coconut.list) or _coconut.isinstance(_coconut_match_temp_105, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_105, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_105) == 2) and (_coconut_match_temp_105[0] == True):  #440 (line in Coconut source)
                            if not _coconut_match_kwargs:  #440 (line in Coconut source)
                                _coconut_match_check_11 = True  #440 (line in Coconut source)
                    if _coconut_match_check_11:  #440 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_105, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_105, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_105, _coconut.str_like_types)):  #440 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((==True, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #440 (line in Coconut source)

                        return _coconut_tail_call_of(unexpected)("wild-card version after ^>= operator")  #440 (line in Coconut source)

            if not _coconut_match_check_11:  #441 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #441 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #441 (line in Coconut source)
                        _coconut_match_temp_106 = _coconut_match_args[0]  #441 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_106, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_106, _coconut.list) or _coconut.isinstance(_coconut_match_temp_106, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_106, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_106) == 2):  #441 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_106[1]  #441 (line in Coconut source)
                            if not _coconut_match_kwargs:  #441 (line in Coconut source)
                                _coconut_match_check_11 = True  #441 (line in Coconut source)
                    if _coconut_match_check_11:  #441 (line in Coconut source)
                        v = _coconut_match_set_name_v  #441 (line in Coconut source)
                        if csv >= CabalSpecV2_0():  #441 (line in Coconut source)
                            if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_106, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_106, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_106, _coconut.str_like_types)):  #441 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, v) if csv >= CabalSpecV2_0())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #441 (line in Coconut source)

                            return _coconut_tail_call_of(pure)(majorBoundVersion(v))  #441 (line in Coconut source)
                        else:  #441 (line in Coconut source)
                            _coconut_match_check_11 = False  #441 (line in Coconut source)
                            if not TYPE_CHECKING:  #441 (line in Coconut source)
                                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #441 (line in Coconut source)

            if not _coconut_match_check_11:  #442 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #442 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #442 (line in Coconut source)
                        _coconut_match_temp_107 = _coconut_match_args[0]  #442 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list) or _coconut.isinstance(_coconut_match_temp_107, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_107, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_107) == 2):  #442 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_107[1]  #442 (line in Coconut source)
                            if not _coconut_match_kwargs:  #442 (line in Coconut source)
                                _coconut_match_check_11 = True  #442 (line in Coconut source)
                    if _coconut_match_check_11:  #442 (line in Coconut source)
                        v = _coconut_match_set_name_v  #442 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_107, _coconut.str_like_types)):  #442 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)

                        return _coconut_tail_call_of(unexpected)(  #442 (line in Coconut source)
                            "major bounded version syntax (caret, ^>=) used. "  #443 (line in Coconut source)
                            + "To use this syntax the package need to specify at least 'cabal-version: 2.0'. "  #444 (line in Coconut source)
                            + "Alternatively, if broader compatibility is important then use: "  #445 (line in Coconut source)
                            + prettyShow(  #446 (line in Coconut source)
                                intersectVersionRanges(  #447 (line in Coconut source)
                                    OrLaterVersion(v), EarlierVersion(majorUpperBound(v)))))  #448 (line in Coconut source)


            if _coconut_match_check_11 is False:  #438 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def major_bound', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)




    @_coconut_tco  #453 (line in Coconut source)
    def one_of(  #453 (line in Coconut source)
        make: _coconut.typing.Callable[[Version], VersionRange],  #454 (line in Coconut source)
        vs: _coconut.typing.Sequence[Version]  #455 (line in Coconut source)
        ) -> ParsecParser[VersionRange]:  #456 (line in Coconut source)
        joined = (  #457 (line in Coconut source)
            (reduce)(lambda acc, vr: unionVersionRanges(vr, acc),  #461 (line in Coconut source)
            (map)(make,  #460 (line in Coconut source)
            (reversed)(vs))))  #459 (line in Coconut source)
        if csv >= CabalSpecV3_0():  #465 (line in Coconut source)
            return _coconut_tail_call_of(pure)(joined)  #464 (line in Coconut source)
        return _coconut_tail_call_of(unexpected)(  #466 (line in Coconut source)
                "version set syntax used. "  #467 (line in Coconut source)
                + "To use this syntax the package needs to specify at least 'cabal-version: 3.0'. "  #468 (line in Coconut source)
                + "Alternatively, if broader compatibility is important then use "  #469 (line in Coconut source)
                + "a series of single version constraints joined with the || operator: "  #470 (line in Coconut source)
                + prettyShow(joined))  #471 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one_of, None, lambda: {"_coconut": lambda: _coconut, "Version": lambda: Version, "VersionRange": lambda: VersionRange,  #453 (line in Coconut source)
        "ParsecParser": lambda: ParsecParser})  #456 (line in Coconut source)


    if TYPE_CHECKING:  #475 (line in Coconut source)
        @_coconut_tco  #475 (line in Coconut source)
        def other(op: str, found: (_coconut.typing.Tuple[bool, Version])) -> ParsecParser[VersionRange]:  #475 (line in Coconut source)

            _coconut.must_not_be_text(_coconut.matched_text((found,)))  #477 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #477 (line in Coconut source)
                _coconut_case_item_4 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #477 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, _coconut.bool) and _coconut_case_item_4 is True  #478 (line in Coconut source)
                return (unexpected(f"wild-card version after non-== operator: {show(op)}"))  #478 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((found,)))  #480 (line in Coconut source)
            _coconut_case_item_5 = found  #480 (line in Coconut source)
            if op == ">=" and _coconut.bool():  #480 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #480 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_5) == 2  #480 (line in Coconut source)
                _coconut_case_v_10 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #480 (line in Coconut source)
                return pure(orLaterVersion(_coconut_case_v_10))  #480 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((found,)))  #481 (line in Coconut source)
            _coconut_case_item_6 = found  #481 (line in Coconut source)
            if op == "<" and _coconut.bool():  #481 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #481 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_6) == 2  #481 (line in Coconut source)
                _coconut_case_v_11 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #481 (line in Coconut source)
                return pure(earlierVersion(_coconut_case_v_11))  #481 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((found,)))  #482 (line in Coconut source)
            _coconut_case_item_7 = found  #482 (line in Coconut source)
            if op == "<=" and _coconut.bool():  #482 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #482 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_7) == 2  #482 (line in Coconut source)
                _coconut_case_v_12 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #482 (line in Coconut source)
                return pure(orEarlierVersion(_coconut_case_v_12))  #482 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((found,)))  #483 (line in Coconut source)
            _coconut_case_item_8 = found  #483 (line in Coconut source)
            if op == ">" and _coconut.bool():  #483 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #483 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_8) == 2  #483 (line in Coconut source)
                _coconut_case_v_13 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #483 (line in Coconut source)
                return pure(laterVersion(_coconut_case_v_13))  #483 (line in Coconut source)
            return unexpected(f"Unknown version operator {show(op)}")  #484 (line in Coconut source)

    else:  #475 (line in Coconut source)
        @_coconut_tco  #475 (line in Coconut source)
        @_coconut_match_params('2 op, found', {"op": 'str', "found": '(_coconut.typing.Tuple[bool, Version])', "return": 'ParsecParser[VersionRange]'}, closure={"str": lambda: str, "_coconut": lambda: _coconut, "bool": lambda: bool, "Version": lambda: Version, "ParsecParser": lambda: ParsecParser, "VersionRange": lambda: VersionRange})  #475 (line in Coconut source)
        def other(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #475 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #475 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #475 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #475 (line in Coconut source)
            if not _coconut_match_check_12:  #477 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("op" not in _coconut_match_kwargs):  #477 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_match_args[0]  #477 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[1]  #477 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_108, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_108, _coconut.list) or _coconut.isinstance(_coconut_match_temp_108, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_108, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_108) == 2) and (_coconut_match_temp_108[0] == True):  #477 (line in Coconut source)
                        if not _coconut_match_kwargs:  #477 (line in Coconut source)
                            _coconut_match_check_12 = True  #477 (line in Coconut source)
                if _coconut_match_check_12:  #477 (line in Coconut source)
                    op = _coconut_match_set_name_op  #477 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_108, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_108, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_108, _coconut.str_like_types)):  #477 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(op, (==True, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #477 (line in Coconut source)

                    return _coconut_tail_call_of(unexpected)(f"wild-card version after non-== operator: {show(op)}")  #478 (line in Coconut source)

            if not _coconut_match_check_12:  #480 (line in Coconut source)
                if _coconut_match_args_len == 2:  #480 (line in Coconut source)
                    if _coconut_match_args[0] == ">=":  #480 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_match_args[1]  #480 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_109, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_109, _coconut.list) or _coconut.isinstance(_coconut_match_temp_109, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_109, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_109) == 2):  #480 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_109[1]  #480 (line in Coconut source)
                            if not _coconut_match_kwargs:  #480 (line in Coconut source)
                                _coconut_match_check_12 = True  #480 (line in Coconut source)
                if _coconut_match_check_12:  #480 (line in Coconut source)
                    v = _coconut_match_set_name_v  #480 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_109, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_109, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_109, _coconut.str_like_types)):  #480 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(">=", (_, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #480 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(orLaterVersion(v))  #480 (line in Coconut source)

            if not _coconut_match_check_12:  #481 (line in Coconut source)
                if _coconut_match_args_len == 2:  #481 (line in Coconut source)
                    if _coconut_match_args[0] == "<":  #481 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_match_args[1]  #481 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list) or _coconut.isinstance(_coconut_match_temp_110, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_110, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_110) == 2):  #481 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_110[1]  #481 (line in Coconut source)
                            if not _coconut_match_kwargs:  #481 (line in Coconut source)
                                _coconut_match_check_12 = True  #481 (line in Coconut source)
                if _coconut_match_check_12:  #481 (line in Coconut source)
                    v = _coconut_match_set_name_v  #481 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_110, _coconut.str_like_types)):  #481 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("<", (_, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #481 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(earlierVersion(v))  #481 (line in Coconut source)

            if not _coconut_match_check_12:  #482 (line in Coconut source)
                if _coconut_match_args_len == 2:  #482 (line in Coconut source)
                    if _coconut_match_args[0] == "<=":  #482 (line in Coconut source)
                        _coconut_match_temp_111 = _coconut_match_args[1]  #482 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_111, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_111, _coconut.list) or _coconut.isinstance(_coconut_match_temp_111, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_111, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_111) == 2):  #482 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_111[1]  #482 (line in Coconut source)
                            if not _coconut_match_kwargs:  #482 (line in Coconut source)
                                _coconut_match_check_12 = True  #482 (line in Coconut source)
                if _coconut_match_check_12:  #482 (line in Coconut source)
                    v = _coconut_match_set_name_v  #482 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_111, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_111, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_111, _coconut.str_like_types)):  #482 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("<=", (_, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #482 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(orEarlierVersion(v))  #482 (line in Coconut source)

            if not _coconut_match_check_12:  #483 (line in Coconut source)
                if _coconut_match_args_len == 2:  #483 (line in Coconut source)
                    if _coconut_match_args[0] == ">":  #483 (line in Coconut source)
                        _coconut_match_temp_112 = _coconut_match_args[1]  #483 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_112, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_112, _coconut.list) or _coconut.isinstance(_coconut_match_temp_112, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_112, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_112) == 2):  #483 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_112[1]  #483 (line in Coconut source)
                            if not _coconut_match_kwargs:  #483 (line in Coconut source)
                                _coconut_match_check_12 = True  #483 (line in Coconut source)
                if _coconut_match_check_12:  #483 (line in Coconut source)
                    v = _coconut_match_set_name_v  #483 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_112, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_112, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_112, _coconut.str_like_types)):  #483 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(">", (_, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #483 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(laterVersion(v))  #483 (line in Coconut source)

            if not _coconut_match_check_12:  #484 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("op" not in _coconut_match_kwargs):  #484 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_match_args[0]  #484 (line in Coconut source)
                    if not _coconut_match_kwargs:  #484 (line in Coconut source)
                        _coconut_match_check_12 = True  #484 (line in Coconut source)
                if _coconut_match_check_12:  #484 (line in Coconut source)
                    op = _coconut_match_set_name_op  #484 (line in Coconut source)

                    return _coconut_tail_call_of(unexpected)(f"Unknown version operator {show(op)}")  #484 (line in Coconut source)


            if _coconut_match_check_12 is False:  #475 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def other', _coconut_match_args, _coconut_match_kwargs)  #475 (line in Coconut source)




    if TYPE_CHECKING:  #486 (line in Coconut source)
        @_coconut_tco  #486 (line in Coconut source)
        def after(op: str) -> ParsecParser[VersionRange]:  #486 (line in Coconut source)

            if op == "-":  #488 (line in Coconut source)
                return ((_coconut_op_U3c_U7c_U3e)(string("any").__fmap__(const(anyVersion)), ((_coconut_op_U2a_U3e)(  #489 (line in Coconut source)
                    string("none"), none))))  #490 (line in Coconut source)
            if op == "==":  #492 (line in Coconut source)
                return (_coconut_op_U2a_U3e)(spaces, ((_coconut_op_U3c_U7c_U3e)(  #492 (line in Coconut source)
                    ((bind)(ver_or_wild, equal_to)),  #493 (line in Coconut source)
                    ((bind)(version_set, _coconut_partial(one_of, thisVersion))))))  #494 (line in Coconut source)
            if op == "^>=":  #496 (line in Coconut source)
                return (_coconut_op_U2a_U3e)(spaces, ((_coconut_op_U3c_U7c_U3e)(  #496 (line in Coconut source)
                    ((bind)(ver_or_wild, major_bound)),  #497 (line in Coconut source)
                    ((bind)(version_set, _coconut_partial(one_of, majorBoundVersion))))))  #498 (line in Coconut source)
            return (_coconut_op_U2a_U3e)(spaces, ((bind)(ver_or_wild, _coconut_partial(other, op))))  #500 (line in Coconut source)

    else:  #486 (line in Coconut source)
        @_coconut_tco  #486 (line in Coconut source)
        @_coconut_match_params('0 op', {"op": 'str', "return": 'ParsecParser[VersionRange]'}, closure={"str": lambda: str, "ParsecParser": lambda: ParsecParser, "VersionRange": lambda: VersionRange})  #486 (line in Coconut source)
        def after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #486 (line in Coconut source)

            _coconut_match_check_13 = False  # type: _coconut.bool  #486 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #486 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #486 (line in Coconut source)
            if not _coconut_match_check_13:  #488 (line in Coconut source)
                if _coconut_match_args_len == 1:  #488 (line in Coconut source)
                    if _coconut_match_args[0] == "-":  #488 (line in Coconut source)
                        if not _coconut_match_kwargs:  #488 (line in Coconut source)
                            _coconut_match_check_13 = True  #488 (line in Coconut source)
                if _coconut_match_check_13:  #488 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(string("any").__fmap__(const(anyVersion)), ((_coconut_op_U2a_U3e)(  #489 (line in Coconut source)
                        string("none"), none)))  #490 (line in Coconut source)

            if not _coconut_match_check_13:  #492 (line in Coconut source)
                if _coconut_match_args_len == 1:  #492 (line in Coconut source)
                    if _coconut_match_args[0] == "==":  #492 (line in Coconut source)
                        if not _coconut_match_kwargs:  #492 (line in Coconut source)
                            _coconut_match_check_13 = True  #492 (line in Coconut source)
                if _coconut_match_check_13:  #492 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(spaces, ((_coconut_op_U3c_U7c_U3e)(  #492 (line in Coconut source)
                        ((bind)(ver_or_wild, equal_to)),  #493 (line in Coconut source)
                        ((bind)(version_set, _coconut_partial(one_of, thisVersion))))))  #494 (line in Coconut source)

            if not _coconut_match_check_13:  #496 (line in Coconut source)
                if _coconut_match_args_len == 1:  #496 (line in Coconut source)
                    if _coconut_match_args[0] == "^>=":  #496 (line in Coconut source)
                        if not _coconut_match_kwargs:  #496 (line in Coconut source)
                            _coconut_match_check_13 = True  #496 (line in Coconut source)
                if _coconut_match_check_13:  #496 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(spaces, ((_coconut_op_U3c_U7c_U3e)(  #496 (line in Coconut source)
                        ((bind)(ver_or_wild, major_bound)),  #497 (line in Coconut source)
                        ((bind)(version_set, _coconut_partial(one_of, majorBoundVersion))))))  #498 (line in Coconut source)

            if not _coconut_match_check_13:  #500 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #500 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #500 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_match_temp_113  #500 (line in Coconut source)
                    if not _coconut_match_kwargs:  #500 (line in Coconut source)
                        _coconut_match_check_13 = True  #500 (line in Coconut source)
                if _coconut_match_check_13:  #500 (line in Coconut source)
                    op = _coconut_match_set_name_op  #500 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(spaces, ((bind)(ver_or_wild, _coconut_partial(other, op))))  #500 (line in Coconut source)


            if _coconut_match_check_13 is False:  #486 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def after', _coconut_match_args, _coconut_match_kwargs)  #486 (line in Coconut source)




    none: ParsecParser[VersionRange] = (  #502 (line in Coconut source)
        pure(noVersion)  #503 (line in Coconut source)
        if csv >= CabalSpecV1_22()  #504 (line in Coconut source)
        else unexpected(  #505 (line in Coconut source)
            "-none version range used. To use this syntax the package needs to specify "  #506 (line in Coconut source)
            + "at least 'cabal-version: 1.22'. Alternatively, if broader compatibility "  #507 (line in Coconut source)
            + "is important then use <0 or other empty range."))  #508 (line in Coconut source)
    op_chars = "<=>^" if csv >= CabalSpecV3_4() else "<=>^-"  #511 (line in Coconut source)
    prim = (bind)(label(munch1((_coconut_complex_partial(_coconut_in, {1: op_chars}, 2, ()))), "operator"), after)  #512 (line in Coconut source)
    factor = ((_coconut_op_U3c_U7c_U3e)(  #513 (line in Coconut source)
        between((_coconut_op_U2a_U3e)(  #514 (line in Coconut source)
            label(char("("), "opening paren"), spaces), (_coconut_op_U2a_U3e)(  #515 (line in Coconut source)
            char(")"), spaces), (_coconut_op_U3c_U2a)(  #516 (line in Coconut source)
            lazy(lambda: expr), spaces)),  #517 (line in Coconut source)
        prim))  #519 (line in Coconut source)

    @_coconut_tco  #522 (line in Coconut source)
    def joined_by(  #522 (line in Coconut source)
        op: str,  #523 (line in Coconut source)
        first: ParsecParser[VersionRange],  #524 (line in Coconut source)
        rest: ParsecParser[VersionRange],  #525 (line in Coconut source)
        join: _coconut.typing.Callable[[VersionRange, VersionRange], VersionRange]  #526 (line in Coconut source)
        ) -> ParsecParser[VersionRange]:  #527 (line in Coconut source)
        return _coconut_tail_call_of((bind))(((_coconut_op_U3c_U2a)(first, spaces)),  #528 (line in Coconut source)
                (lambda a: (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(string(op), check_op), spaces), rest)).__fmap__(lambda b: join(a, b)),  #529 (line in Coconut source)
                pure(a))))  #530 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(joined_by, None,  #522 (line in Coconut source)
        lambda: {"str": lambda: str, "ParsecParser": lambda: ParsecParser, "VersionRange": lambda: VersionRange, "_coconut": lambda: _coconut})  #523 (line in Coconut source)


    term: ParsecParser[VersionRange] = joined_by(  #534 (line in Coconut source)
        "&&", factor, lazy(lambda: term), intersectVersionRanges)  #535 (line in Coconut source)
    expr: ParsecParser[VersionRange] = ((_coconut_op_U2a_U3e)(  #537 (line in Coconut source)
        spaces, joined_by("||", term, lazy(lambda: expr), unionVersionRanges)))  #538 (line in Coconut source)
    return expr  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versionRangeParser)  #386 (line in Coconut source)


__all__ = [  #543 (line in Coconut source)
    "anyVersion",  #544 (line in Coconut source)
    "EarlierVersion",  #545 (line in Coconut source)
    "earlierVersion",  #546 (line in Coconut source)
    "foldVersionRange",  #547 (line in Coconut source)
    "hasGTLowerBound",  #548 (line in Coconut source)
    "hasLEUpperBound",  #549 (line in Coconut source)
    "hasLowerBound",  #550 (line in Coconut source)
    "hasTrailingZeroUpperBound",  #551 (line in Coconut source)
    "hasUpperBound",  #552 (line in Coconut source)
    "IntersectVersionRanges",  #553 (line in Coconut source)
    "intersectVersionRanges",  #554 (line in Coconut source)
    "isAnyVersionLight",  #555 (line in Coconut source)
    "isWildcardRange",  #556 (line in Coconut source)
    "laterVersion",  #557 (line in Coconut source)
    "LaterVersion",  #558 (line in Coconut source)
    "MajorBoundVersion",  #559 (line in Coconut source)
    "majorBoundVersion",  #560 (line in Coconut source)
    "majorUpperBound",  #561 (line in Coconut source)
    "mapVersionRange",  #562 (line in Coconut source)
    "normaliseVersionRange",  #563 (line in Coconut source)
    "notThisVersion",  #564 (line in Coconut source)
    "noVersion",  #565 (line in Coconut source)
    "OrEarlierVersion",  #566 (line in Coconut source)
    "orEarlierVersion",  #567 (line in Coconut source)
    "orLaterVersion",  #568 (line in Coconut source)
    "OrLaterVersion",  #569 (line in Coconut source)
    "thisVersion",  #570 (line in Coconut source)
    "ThisVersion",  #571 (line in Coconut source)
    "UnionVersionRanges",  #572 (line in Coconut source)
    "unionVersionRanges",  #573 (line in Coconut source)
    "VersionRange",  #574 (line in Coconut source)
    "versionRangeParser",  #575 (line in Coconut source)
    "wildcardUpperBound",  #576 (line in Coconut source)
    "withinRange",  #577 (line in Coconut source)
    "withinVersion"]  #578 (line in Coconut source)
