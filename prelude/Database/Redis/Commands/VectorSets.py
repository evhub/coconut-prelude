#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x203b044b

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/VectorSets.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.VectorSets: sets of vectors, for finding similar ones
(Redis 8).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #10 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #10 (line in Coconut source)
from prelude.Database.Redis.Protocol import MultiBulk  #11 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #11 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #12 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #12 (line in Coconut source)
from prelude.Database.Redis.Types import enumerated  #12 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #12 (line in Coconut source)
from prelude.Database.Redis.Types import option  #12 (line in Coconut source)
from prelude.Database.Redis.Types import record  #12 (line in Coconut source)


class _coconut_union_VAddQuantization(_coconut.union_base):  #17 (line in Coconut source)
    """
    data VAddQuantization = VAddNoQuant | VAddQ8 | VAddBin
    """  #20 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VAddNoQuant], _coconut.typing.Type[VAddQ8], _coconut.typing.Type[VAddBin]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VAddQuantization]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('VAddNoQuant', 'VAddQ8', 'VAddBin')  #17 (line in Coconut source)

    if TYPE_CHECKING:  #26 (line in Coconut source)
        def __encode__(self: VAddQuantization) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #26 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #26 (line in Coconut source)
                if _coconut.isinstance(self, VAddNoQuant) or _coconut.isinstance(self, VAddQ8) or _coconut.isinstance(self, VAddBin):  #26 (line in Coconut source)
                    pass  #26 (line in Coconut source)
                else:  #26 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #26 (line in Coconut source)
            if _coconut.isinstance(self, VAddNoQuant):  #28 (line in Coconut source)
                return b"NOQUANT"  #28 (line in Coconut source)
            if _coconut.isinstance(self, VAddQ8):  #29 (line in Coconut source)
                return b"Q8"  #29 (line in Coconut source)
            if _coconut.isinstance(self, VAddBin):  #30 (line in Coconut source)
                return b"BIN"  #30 (line in Coconut source)


            raise _coconut.NotImplementedError  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #26 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #26 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #26 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #26 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
            if not _coconut_match_check_0:  #28 (line in Coconut source)
                if _coconut_match_args_len == 1:  #28 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #28 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, VAddNoQuant):  #28 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is VAddNoQuant and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, VAddNoQuant, 'VAddNoQuant', 0)  #28 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #28 (line in Coconut source)
                            if not _coconut_match_kwargs:  #28 (line in Coconut source)
                                _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)

                    return b"NOQUANT"  #28 (line in Coconut source)

            if not _coconut_match_check_0:  #29 (line in Coconut source)
                if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #29 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, VAddQ8):  #29 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is VAddQ8 and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, VAddQ8, 'VAddQ8', 0)  #29 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #29 (line in Coconut source)
                            if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)

                    return b"Q8"  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #30 (line in Coconut source)
                if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, VAddBin):  #30 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is VAddBin and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, VAddBin, 'VAddBin', 0)  #30 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)

                    return b"BIN"  #30 (line in Coconut source)



            if _coconut_match_check_0 is False:  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #17 (line in Coconut source)
_coconut.class_named(_coconut_py_str('VAddQuantization'))(_coconut_union_VAddQuantization)  #17 (line in Coconut source)
class VAddNoQuant(_coconut_union_VAddQuantization, _coconut.collections.namedtuple("VAddNoQuant", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class VAddQ8(_coconut_union_VAddQuantization, _coconut.collections.namedtuple("VAddQ8", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class VAddBin(_coconut_union_VAddQuantization, _coconut.collections.namedtuple("VAddBin", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)


if TYPE_CHECKING:  #17 (line in Coconut source)
    VAddQuantization = VAddNoQuant | VAddQ8 | VAddBin  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_VAddQuantization.__union_variants__ = (VAddNoQuant, VAddQ8, VAddBin)  #17 (line in Coconut source)
    _coconut_union_VAddQuantization.__union__ = _coconut_union_VAddQuantization  #17 (line in Coconut source)
    VAddQuantization = _coconut_union_VAddQuantization  #17 (line in Coconut source)

class VAddOpts(_coconut.typing.NamedTuple("VAddOpts", [("vAddReduceDim", 'Maybe[int]'), ("vAddCas", 'bool'), ("vAddQuantization", 'Maybe[VAddQuantization]'), ("vAddBuildExplorationFactor", 'Maybe[int]'), ("vAddAttributes", 'Maybe[ByteString]'), ("vAddNumLinks", 'Maybe[int]')])):  #33 (line in Coconut source)
    """
    data VAddOpts = VAddOpts {..}
    """  #43 (line in Coconut source)


#: defaultVAddOpts :: VAddOpts
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('vAddReduceDim', 'vAddCas', 'vAddQuantization', 'vAddBuildExplorationFactor', 'vAddAttributes', 'vAddNumLinks')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        vAddReduceDim: Maybe[int]  #33 (line in Coconut source)
        vAddCas: bool  #33 (line in Coconut source)
        vAddQuantization: Maybe[VAddQuantization]  #33 (line in Coconut source)
        vAddBuildExplorationFactor: Maybe[int]  #33 (line in Coconut source)
        vAddAttributes: Maybe[ByteString]  #33 (line in Coconut source)
        vAddNumLinks: Maybe[int]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vAddReduceDim, vAddCas, vAddQuantization, vAddBuildExplorationFactor, vAddAttributes, vAddNumLinks,) = _coconut.data_field_getters(6)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    def __new__(cls,  #33 (line in Coconut source)
        vAddReduceDim: Maybe[int]=nothing,  #34 (line in Coconut source)
        vAddCas: bool=False,  #35 (line in Coconut source)
        vAddQuantization: Maybe[VAddQuantization]=nothing,  #36 (line in Coconut source)
        vAddBuildExplorationFactor: Maybe[int]=nothing,  #37 (line in Coconut source)
        vAddAttributes: Maybe[ByteString]=nothing,  #38 (line in Coconut source)
        vAddNumLinks: Maybe[int]=nothing):  #39 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (vAddReduceDim, vAddCas, vAddQuantization, vAddBuildExplorationFactor, vAddAttributes, vAddNumLinks))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #33 (line in Coconut source)
        _field_defaults = {"vAddReduceDim": __new__.__defaults__[0], "vAddCas": __new__.__defaults__[1], "vAddQuantization": __new__.__defaults__[2], "vAddBuildExplorationFactor": __new__.__defaults__[3], "vAddAttributes": __new__.__defaults__[4], "vAddNumLinks": __new__.__defaults__[5]}  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vAddReduceDim', 'vAddCas', 'vAddQuantization', 'vAddBuildExplorationFactor', 'vAddAttributes', 'vAddNumLinks'))  #33 (line in Coconut source)

defaultVAddOpts: VAddOpts = VAddOpts()  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)


class _coconut_union_VQuantization(_coconut.union_base):  #50 (line in Coconut source)
    """
    data VQuantization = VQuantizationFP32 | VQuantizationBin | VQuantizationQ8
    """  #53 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VQuantizationFP32], _coconut.typing.Type[VQuantizationBin], _coconut.typing.Type[VQuantizationQ8]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VQuantization]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('VQuantizationFP32', 'VQuantizationBin', 'VQuantizationQ8')  #50 (line in Coconut source)

    if TYPE_CHECKING:  #59 (line in Coconut source)
        def __encode__(self: VQuantization) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #59 (line in Coconut source)
                if _coconut.isinstance(self, VQuantizationFP32) or _coconut.isinstance(self, VQuantizationBin) or _coconut.isinstance(self, VQuantizationQ8):  #59 (line in Coconut source)
                    pass  #59 (line in Coconut source)
                else:  #59 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #59 (line in Coconut source)
            if _coconut.isinstance(self, VQuantizationFP32):  #61 (line in Coconut source)
                return b"FP32"  #61 (line in Coconut source)
            if _coconut.isinstance(self, VQuantizationBin):  #62 (line in Coconut source)
                return b"BIN"  #62 (line in Coconut source)
            if _coconut.isinstance(self, VQuantizationQ8):  #63 (line in Coconut source)
                return b"Q8"  #63 (line in Coconut source)

            raise _coconut.NotImplementedError  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #59 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #59 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #59 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #59 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
            if not _coconut_match_check_1:  #61 (line in Coconut source)
                if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, VQuantizationFP32):  #61 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is VQuantizationFP32 and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, VQuantizationFP32, 'VQuantizationFP32', 0)  #61 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_1 = True  #61 (line in Coconut source)
                if _coconut_match_check_1:  #61 (line in Coconut source)

                    return b"FP32"  #61 (line in Coconut source)

            if not _coconut_match_check_1:  #62 (line in Coconut source)
                if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, VQuantizationBin):  #62 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is VQuantizationBin and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, VQuantizationBin, 'VQuantizationBin', 0)  #62 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_1 = True  #62 (line in Coconut source)
                if _coconut_match_check_1:  #62 (line in Coconut source)

                    return b"BIN"  #62 (line in Coconut source)

            if not _coconut_match_check_1:  #63 (line in Coconut source)
                if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, VQuantizationQ8):  #63 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is VQuantizationQ8 and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, VQuantizationQ8, 'VQuantizationQ8', 0)  #63 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_1 = True  #63 (line in Coconut source)
                if _coconut_match_check_1:  #63 (line in Coconut source)

                    return b"Q8"  #63 (line in Coconut source)


            if _coconut_match_check_1 is False:  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)




    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, VQuantization]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(enumerated)(  #66 (line in Coconut source)
            _QUANTIZATIONS, r)  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)
_coconut.class_named(_coconut_py_str('VQuantization'))(_coconut_union_VQuantization)  #50 (line in Coconut source)
class VQuantizationFP32(_coconut_union_VQuantization, _coconut.collections.namedtuple("VQuantizationFP32", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class VQuantizationBin(_coconut_union_VQuantization, _coconut.collections.namedtuple("VQuantizationBin", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class VQuantizationQ8(_coconut_union_VQuantization, _coconut.collections.namedtuple("VQuantizationQ8", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    VQuantization = VQuantizationFP32 | VQuantizationBin | VQuantizationQ8  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_VQuantization.__union_variants__ = (VQuantizationFP32, VQuantizationBin, VQuantizationQ8)  #50 (line in Coconut source)
    _coconut_union_VQuantization.__union__ = _coconut_union_VQuantization  #50 (line in Coconut source)
    VQuantization = _coconut_union_VQuantization  #50 (line in Coconut source)

_QUANTIZATIONS: dict[_coconut.typing.Union[int, bytes], VQuantization] = {  #71 (line in Coconut source)
    b"fp32": VQuantizationFP32(),  #72 (line in Coconut source)
    b"f32": VQuantizationFP32(),  #73 (line in Coconut source)
    b"bin": VQuantizationBin(),  #74 (line in Coconut source)
    b"q8": VQuantizationQ8(),  #75 (line in Coconut source)
    b"int8": VQuantizationQ8()}  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


class VEmbRawResponse(_coconut.typing.NamedTuple("VEmbRawResponse", [("vEmbRawQuantization", 'VQuantization'), ("vEmbRawData", 'bytes'), ("vEmbRawNorm", 'float'), ("vEmbRawRange", 'Maybe[float]')])):  #80 (line in Coconut source)
    """
    data VEmbRawResponse = VEmbRawResponse {..}
    """  #88 (line in Coconut source)


    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('vEmbRawQuantization', 'vEmbRawData', 'vEmbRawNorm', 'vEmbRawRange')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        vEmbRawQuantization: VQuantization  #80 (line in Coconut source)
        vEmbRawData: bytes  #80 (line in Coconut source)
        vEmbRawNorm: float  #80 (line in Coconut source)
        vEmbRawRange: Maybe[float]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vEmbRawQuantization, vEmbRawData, vEmbRawNorm, vEmbRawRange,) = _coconut.data_field_getters(4)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vEmbRawQuantization', 'vEmbRawData', 'vEmbRawNorm', 'vEmbRawRange'))  #80 (line in Coconut source)

class VInfoResponse(_coconut.typing.NamedTuple("VInfoResponse", [("vInfoQuantization", 'Maybe[bytes]'), ("vInfoVectorDim", 'Maybe[int]'), ("vInfoSize", 'Maybe[int]'), ("vInfoMaxLevel", 'Maybe[int]'), ("vInfoUid", 'Maybe[int]'), ("vInfoHnswMaxNodeUid", 'Maybe[int]')])):  #91 (line in Coconut source)
    """
    data VInfoResponse = VInfoResponse {..}
    """  #101 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('vInfoQuantization', 'vInfoVectorDim', 'vInfoSize', 'vInfoMaxLevel', 'vInfoUid', 'vInfoHnswMaxNodeUid')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        vInfoQuantization: Maybe[bytes]  #91 (line in Coconut source)
        vInfoVectorDim: Maybe[int]  #91 (line in Coconut source)
        vInfoSize: Maybe[int]  #91 (line in Coconut source)
        vInfoMaxLevel: Maybe[int]  #91 (line in Coconut source)
        vInfoUid: Maybe[int]  #91 (line in Coconut source)
        vInfoHnswMaxNodeUid: Maybe[int]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vInfoQuantization, vInfoVectorDim, vInfoSize, vInfoMaxLevel, vInfoUid, vInfoHnswMaxNodeUid,) = _coconut.data_field_getters(6)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

    @staticmethod  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, VInfoResponse]:  #103 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #103 (line in Coconut source)
            VInfoResponse, [  #104 (line in Coconut source)
                "quant-type",  #106 (line in Coconut source)
                "vector-dim",  #107 (line in Coconut source)
                "size",  #108 (line in Coconut source)
                "max-level",  #109 (line in Coconut source)
                "vset-uid",  #110 (line in Coconut source)
                "hnsw-max-node-uid"],  #111 (line in Coconut source)
            r)  #113 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vInfoQuantization', 'vInfoVectorDim', 'vInfoSize', 'vInfoMaxLevel', 'vInfoUid', 'vInfoHnswMaxNodeUid'))  #103 (line in Coconut source)

class VLinksResponse(_coconut.typing.NamedTuple("VLinksResponse", [("vLinksLayers", '_coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]')])):  #117 (line in Coconut source)
    """
    data VLinksResponse = VLinksResponse {..}
    """  #120 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('vLinksLayers',)  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        vLinksLayers: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vLinksLayers,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)

    @staticmethod  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, VLinksResponse]:  #122 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]  #123 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(VLinksResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]', _coconut_type_expr_0], r))  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vLinksLayers',))  #122 (line in Coconut source)

class VLinksWithScoresResponse(_coconut.typing.NamedTuple("VLinksWithScoresResponse", [("vLinksWithScoresLayers", '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]')])):  #127 (line in Coconut source)
    """
    data VLinksWithScoresResponse = VLinksWithScoresResponse {..}
    """  #130 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('vLinksWithScoresLayers',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        vLinksWithScoresLayers: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vLinksWithScoresLayers,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)

    @staticmethod  #131 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, VLinksWithScoresResponse]:  #132 (line in Coconut source)
        _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]  #133 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(VLinksWithScoresResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]]', _coconut_type_expr_1], r))  #133 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vLinksWithScoresLayers',))  #132 (line in Coconut source)

class _coconut_union_VSimQuery(_coconut.union_base):  #137 (line in Coconut source)
    """
    data VSimQuery = VSimByElement ByteString | VSimByFp32 ByteString |
        VSimByValues (NonEmpty Double)
    """  #141 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VSimByElement], _coconut.typing.Type[VSimByFp32], _coconut.typing.Type[VSimByValues]], ...]]'  #137 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VSimQuery]]'  #137 (line in Coconut source)
    else:  #137 (line in Coconut source)
        _coconut_union_variants = ('VSimByElement', 'VSimByFp32', 'VSimByValues')  #137 (line in Coconut source)
_coconut.class_named(_coconut_py_str('VSimQuery'))(_coconut_union_VSimQuery)  #137 (line in Coconut source)
class VSimByElement(_coconut_union_VSimQuery, _coconut.typing.NamedTuple("VSimByElement", [("x", 'ByteString')]), _coconut.union_variant):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('x',)  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        x: ByteString  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #142 (line in Coconut source)
class VSimByFp32(_coconut_union_VSimQuery, _coconut.typing.NamedTuple("VSimByFp32", [("x", 'ByteString')]), _coconut.union_variant):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('x',)  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        x: ByteString  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #143 (line in Coconut source)
class VSimByValues(_coconut_union_VSimQuery, _coconut.typing.NamedTuple("VSimByValues", [("x", '_coconut.typing.Sequence[float]')]), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('x',)  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        x: _coconut.typing.Sequence[float]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #144 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    VSimQuery = VSimByElement | VSimByFp32 | VSimByValues  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    _coconut_union_VSimQuery.__union_variants__ = (VSimByElement, VSimByFp32, VSimByValues)  #137 (line in Coconut source)
    _coconut_union_VSimQuery.__union__ = _coconut_union_VSimQuery  #137 (line in Coconut source)
    VSimQuery = _coconut_union_VSimQuery  #137 (line in Coconut source)

class VSimOpts(_coconut.typing.NamedTuple("VSimOpts", [("vSimCount", 'Maybe[int]'), ("vSimEpsilon", 'Maybe[float]'), ("vSimEf", 'Maybe[int]'), ("vSimFilter", 'Maybe[ByteString]'), ("vSimFilterEf", 'Maybe[int]'), ("vSimTruth", 'bool'), ("vSimNoThread", 'bool')])):  #147 (line in Coconut source)
    """
    data VSimOpts = VSimOpts {..}
    """  #158 (line in Coconut source)


#: defaultVSimOpts :: VSimOpts
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('vSimCount', 'vSimEpsilon', 'vSimEf', 'vSimFilter', 'vSimFilterEf', 'vSimTruth', 'vSimNoThread')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        vSimCount: Maybe[int]  #147 (line in Coconut source)
        vSimEpsilon: Maybe[float]  #147 (line in Coconut source)
        vSimEf: Maybe[int]  #147 (line in Coconut source)
        vSimFilter: Maybe[ByteString]  #147 (line in Coconut source)
        vSimFilterEf: Maybe[int]  #147 (line in Coconut source)
        vSimTruth: bool  #147 (line in Coconut source)
        vSimNoThread: bool  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vSimCount, vSimEpsilon, vSimEf, vSimFilter, vSimFilterEf, vSimTruth, vSimNoThread,) = _coconut.data_field_getters(7)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    def __new__(cls,  #147 (line in Coconut source)
        vSimCount: Maybe[int]=nothing,  #148 (line in Coconut source)
        vSimEpsilon: Maybe[float]=nothing,  #149 (line in Coconut source)
        vSimEf: Maybe[int]=nothing,  #150 (line in Coconut source)
        vSimFilter: Maybe[ByteString]=nothing,  #151 (line in Coconut source)
        vSimFilterEf: Maybe[int]=nothing,  #152 (line in Coconut source)
        vSimTruth: bool=False,  #153 (line in Coconut source)
        vSimNoThread: bool=False):  #154 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (vSimCount, vSimEpsilon, vSimEf, vSimFilter, vSimFilterEf, vSimTruth, vSimNoThread))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #147 (line in Coconut source)
        _field_defaults = {"vSimCount": __new__.__defaults__[0], "vSimEpsilon": __new__.__defaults__[1], "vSimEf": __new__.__defaults__[2], "vSimFilter": __new__.__defaults__[3], "vSimFilterEf": __new__.__defaults__[4], "vSimTruth": __new__.__defaults__[5], "vSimNoThread": __new__.__defaults__[6]}  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vSimCount', 'vSimEpsilon', 'vSimEf', 'vSimFilter', 'vSimFilterEf', 'vSimTruth', 'vSimNoThread'))  #147 (line in Coconut source)

defaultVSimOpts: VSimOpts = VSimOpts()  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


class VSimWithAttribsResult(_coconut.typing.NamedTuple("VSimWithAttribsResult", [("vSimResultElement", 'bytes'), ("vSimResultScore", 'float'), ("vSimResultAttributes", 'Maybe[bytes]')])):  #165 (line in Coconut source)
    """
    data VSimWithAttribsResult = VSimWithAttribsResult {..}
    """  #172 (line in Coconut source)


    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('vSimResultElement', 'vSimResultScore', 'vSimResultAttributes')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        vSimResultElement: bytes  #165 (line in Coconut source)
        vSimResultScore: float  #165 (line in Coconut source)
        vSimResultAttributes: Maybe[bytes]  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vSimResultElement, vSimResultScore, vSimResultAttributes,) = _coconut.data_field_getters(3)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vSimResultElement', 'vSimResultScore', 'vSimResultAttributes'))  #165 (line in Coconut source)

class VSimWithAttribsResponse(_coconut.typing.NamedTuple("VSimWithAttribsResponse", [("vSimWithAttribsResults", '_coconut.typing.Sequence[VSimWithAttribsResult]')])):  #175 (line in Coconut source)
    """
    data VSimWithAttribsResponse = VSimWithAttribsResponse {..}
    """  #178 (line in Coconut source)

    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('vSimWithAttribsResults',)  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        vSimWithAttribsResults: _coconut.typing.Sequence[VSimWithAttribsResult]  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vSimWithAttribsResults,) = _coconut.data_field_getters(1)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)

    @staticmethod  #180 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, VSimWithAttribsResponse]:  #181 (line in Coconut source)
        _coconut_case_match_to_0 = r  #182 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #183 (line in Coconut source)
        if TYPE_CHECKING:  #183 (line in Coconut source)
            _coconut_match_set_name_rs = _coconut_sentinel  #183 (line in Coconut source)
            rs = _coconut_sentinel  #183 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, MultiBulk):  #183 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #183 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_temp_12[0]  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Just):  #183 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #183 (line in Coconut source)
                        _coconut_match_set_name_rs = _coconut_match_temp_14[0]  #183 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #183 (line in Coconut source)
        if _coconut_case_match_check_0:  #183 (line in Coconut source)
            rs = _coconut_match_set_name_rs  #183 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #183 (line in Coconut source)
            _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[VSimWithAttribsResult]  #184 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(VSimWithAttribsResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[VSimWithAttribsResult]', _coconut_type_expr_2],  #184 (line in Coconut source)
                MultiBulk(Just([  #186 (line in Coconut source)
                    MultiBulk(Just(rs[i:i + 3])) for i in range(0, len(rs), 3)]))))  #187 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #190 (line in Coconut source)
            return _coconut_tail_call_of(Left)(r)  #191 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vSimWithAttribsResults',))  #191 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def vadd(key: ByteString, vector: _coconut.typing.Sequence[float], element: ByteString) -> Returning[bool]:  #194 (line in Coconut source)
    """
    vadd :: RedisCtx m f => ByteString -> NonEmpty Double -> ByteString -> m (f Bool)
    -- adds a new element to a vector set, or updates its vector if it already
    --  exists
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(vaddOpts)(key, vector, element, defaultVAddOpts)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vadd)  #194 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def vaddOpts(  #203 (line in Coconut source)
    key: ByteString,  #204 (line in Coconut source)
    vector: _coconut.typing.Sequence[float],  #205 (line in Coconut source)
    element: ByteString,  #206 (line in Coconut source)
    opts: VAddOpts  #207 (line in Coconut source)
    ) -> Returning[bool]:  #208 (line in Coconut source)
    """
    vaddOpts :: RedisCtx m f => ByteString -> NonEmpty Double -> ByteString -> VAddOpts -> m (f Bool)
    -- adds a new element to a vector set, or updates its vector if it already
    --  exists
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #214 (line in Coconut source)
        bool, [  #215 (line in Coconut source)
            "VADD",  #217 (line in Coconut source)
            key,  #218 (line in Coconut source)
            *option(opts.vAddReduceDim, "REDUCE"),  #219 (line in Coconut source)
            "VALUES",  #220 (line in Coconut source)
            len(vector),  #221 (line in Coconut source)
            *vector,  #222 (line in Coconut source)
            element,  #223 (line in Coconut source)
            *flag(opts.vAddCas, "CAS"),  #224 (line in Coconut source)
            *option(opts.vAddQuantization),  #225 (line in Coconut source)
            *option(opts.vAddBuildExplorationFactor, "EF"),  #226 (line in Coconut source)
            *option(opts.vAddAttributes, "SETATTR"),  #227 (line in Coconut source)
            *option(opts.vAddNumLinks, "M")])  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vaddOpts)  #203 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def vcard(key: ByteString) -> Returning[int]:  #233 (line in Coconut source)
    """
    vcard :: RedisCtx m f => ByteString -> m (f Integer)
    -- return the number of elements in the specified vector set
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["VCARD", key])  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcard)  #233 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def vdim(key: ByteString) -> Returning[int]:  #241 (line in Coconut source)
    """
    vdim :: RedisCtx m f => ByteString -> m (f Integer)
    -- return the number of dimensions of the vectors in the specified vector set
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["VDIM", key])  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vdim)  #241 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def vemb(key: ByteString, element: ByteString) -> Returning[_coconut.typing.Sequence[float]]:  #249 (line in Coconut source)
    """
    vemb :: RedisCtx m f => ByteString -> ByteString -> m (f [Double])
    -- return the approximate vector associated with a given element in the vector
    --  set
    """  #254 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[float]  #255 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[float]', _coconut_type_expr_3], ["VEMB", key, element])  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vemb)  #249 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def vembRaw(key: ByteString, element: ByteString) -> Returning[Maybe[VEmbRawResponse]]:  #258 (line in Coconut source)
    """
    vembRaw :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe VEmbRawResponse))
    -- return the raw internal representation of the vector associated with a given
    --  element in the vector set
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[VEmbRawResponse], ["VEMB", key, element, "RAW"])  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vembRaw)  #258 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def vgetattr(key: ByteString, element: ByteString) -> Returning[Maybe[bytes]]:  #267 (line in Coconut source)
    """
    vgetattr :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe ByteString))
    -- retrieve the JSON attributes of an element in a vector set
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["VGETATTR", key, element])  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vgetattr)  #267 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def vinfo(key: ByteString) -> Returning[Maybe[VInfoResponse]]:  #275 (line in Coconut source)
    """
    vinfo :: RedisCtx m f => ByteString -> m (f (Maybe VInfoResponse))
    -- return metadata and internal details about a vector set
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[VInfoResponse], ["VINFO", key])  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vinfo)  #275 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def vismember(key: ByteString, element: ByteString) -> Returning[bool]:  #283 (line in Coconut source)
    """
    vismember :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- check if an element exists in a vector set
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["VISMEMBER", key, element])  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vismember)  #283 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def vlinks(key: ByteString, element: ByteString) -> Returning[Maybe[VLinksResponse]]:  #291 (line in Coconut source)
    """
    vlinks :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe VLinksResponse))
    -- return the neighbors of a specified element in a vector set
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[VLinksResponse], ["VLINKS", key, element])  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vlinks)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def vlinksWithScores(  #299 (line in Coconut source)
    key: ByteString,  #300 (line in Coconut source)
    element: ByteString  #301 (line in Coconut source)
    ) -> Returning[Maybe[VLinksWithScoresResponse]]:  #302 (line in Coconut source)
    """
    vlinksWithScores :: RedisCtx m f => ByteString -> ByteString -> m (f (Maybe VLinksWithScoresResponse))
    -- return the neighbors of a specified element in a vector set together with
    --  their similarity scores
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[VLinksWithScoresResponse], ["VLINKS", key, element, "WITHSCORES"])  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vlinksWithScores)  #299 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def vrandmember(key: ByteString) -> Returning[Maybe[bytes]]:  #311 (line in Coconut source)
    """
    vrandmember :: RedisCtx m f => ByteString -> m (f (Maybe ByteString))
    -- return one random element from a vector set
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["VRANDMEMBER", key])  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrandmember)  #311 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def vrandmemberCount(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #319 (line in Coconut source)
    """
    vrandmemberCount :: RedisCtx m f => ByteString -> Integer -> m (f [ByteString])
    -- return one or multiple random elements from a vector set
    """  #323 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #324 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_4], ["VRANDMEMBER", key, count])  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrandmemberCount)  #319 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def vrange(key: ByteString, start: ByteString, end: ByteString) -> Returning[_coconut.typing.Sequence[bytes]]:  #327 (line in Coconut source)
    """
    vrange :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f [ByteString])
    -- returns elements in a lexicographical range
    """  #331 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #332 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_5], ["VRANGE", key, start, end])  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrange)  #327 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def vrangeCount(  #335 (line in Coconut source)
    key: ByteString,  #336 (line in Coconut source)
    start: ByteString,  #337 (line in Coconut source)
    end: ByteString,  #338 (line in Coconut source)
    count: int  #339 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[bytes]]:  #340 (line in Coconut source)
    """
    vrangeCount :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Integer -> m (f [ByteString])
    -- returns elements in a lexicographical range
    """  #344 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #345 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_6], ["VRANGE", key, start, end, count])  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrangeCount)  #335 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def vrem(key: ByteString, element: ByteString) -> Returning[bool]:  #348 (line in Coconut source)
    """
    vrem :: RedisCtx m f => ByteString -> ByteString -> m (f Bool)
    -- remove an element from a vector set
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["VREM", key, element])  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrem)  #348 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def vsetattr(  #356 (line in Coconut source)
    key: ByteString,  #357 (line in Coconut source)
    element: ByteString,  #358 (line in Coconut source)
    attributes: ByteString  #359 (line in Coconut source)
    ) -> Returning[bool]:  #360 (line in Coconut source)
    """
    vsetattr :: RedisCtx m f => ByteString -> ByteString -> ByteString -> m (f Bool)
    -- associate or remove the JSON attributes of an element in a vector set
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["VSETATTR", key, element, attributes])  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsetattr)  #356 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def vsim(key: ByteString, query: VSimQuery) -> Returning[_coconut.typing.Sequence[bytes]]:  #368 (line in Coconut source)
    """
    vsim :: RedisCtx m f => ByteString -> VSimQuery -> m (f [ByteString])
    -- return elements similar to a given vector or element
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(vsimOpts)(key, query, defaultVSimOpts)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsim)  #368 (line in Coconut source)


if TYPE_CHECKING:  #376 (line in Coconut source)
    def _vSimQueryArgs(query: VSimQuery) -> T.List[T.Any]:  #376 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #376 (line in Coconut source)
            if _coconut.isinstance(query, VSimByElement) or _coconut.isinstance(query, VSimByFp32) or _coconut.isinstance(query, VSimByValues):  #376 (line in Coconut source)
                pass  #376 (line in Coconut source)
            else:  #376 (line in Coconut source)
                _coconut.match_must_be_total(query)  #376 (line in Coconut source)
        if _coconut.isinstance(query, VSimByElement):  #378 (line in Coconut source)
            element = query.x  #378 (line in Coconut source)
            return ["ELE", element]  #378 (line in Coconut source)
        if _coconut.isinstance(query, VSimByFp32):  #379 (line in Coconut source)
            rawVector = query.x  #379 (line in Coconut source)
            return ["FP32", rawVector]  #379 (line in Coconut source)
        if _coconut.isinstance(query, VSimByValues):  #380 (line in Coconut source)
            values = query.x  #380 (line in Coconut source)
            return ["VALUES", len(values), *values]  #380 (line in Coconut source)


        raise _coconut.NotImplementedError  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    @_coconut_match_params('1 query', {"query": 'VSimQuery', "return": 'T.List[T.Any]'})  #376 (line in Coconut source)
    def _vSimQueryArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #376 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #376 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #376 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #376 (line in Coconut source)
        if not _coconut_match_check_2:  #378 (line in Coconut source)
            if _coconut_match_args_len == 1:  #378 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #378 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, VSimByElement):  #378 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is VSimByElement and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, VSimByElement, 'VSimByElement', 1)  #378 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #378 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_16[0]  #378 (line in Coconut source)
                        if not _coconut_match_kwargs:  #378 (line in Coconut source)
                            _coconut_match_check_2 = True  #378 (line in Coconut source)
            if _coconut_match_check_2:  #378 (line in Coconut source)
                element = _coconut_match_set_name_element  #378 (line in Coconut source)

                return ["ELE", element]  #378 (line in Coconut source)

        if not _coconut_match_check_2:  #379 (line in Coconut source)
            if _coconut_match_args_len == 1:  #379 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #379 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, VSimByFp32):  #379 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is VSimByFp32 and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, VSimByFp32, 'VSimByFp32', 1)  #379 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #379 (line in Coconut source)
                        _coconut_match_set_name_rawVector = _coconut_match_temp_18[0]  #379 (line in Coconut source)
                        if not _coconut_match_kwargs:  #379 (line in Coconut source)
                            _coconut_match_check_2 = True  #379 (line in Coconut source)
            if _coconut_match_check_2:  #379 (line in Coconut source)
                rawVector = _coconut_match_set_name_rawVector  #379 (line in Coconut source)

                return ["FP32", rawVector]  #379 (line in Coconut source)

        if not _coconut_match_check_2:  #380 (line in Coconut source)
            if _coconut_match_args_len == 1:  #380 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, VSimByValues):  #380 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is VSimByValues and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, VSimByValues, 'VSimByValues', 1)  #380 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #380 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_20[0]  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_2 = True  #380 (line in Coconut source)
            if _coconut_match_check_2:  #380 (line in Coconut source)
                values = _coconut_match_set_name_values  #380 (line in Coconut source)

                return ["VALUES", len(values), *values]  #380 (line in Coconut source)



        if _coconut_match_check_2 is False:  #376 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _vSimQueryArgs', _coconut_match_args, _coconut_match_kwargs)  #376 (line in Coconut source)




def _vSimOptsArgs(opts: VSimOpts) -> T.List[T.Any]:  #383 (line in Coconut source)
    return [  #384 (line in Coconut source)
        *option(opts.vSimCount, "COUNT"),  #385 (line in Coconut source)
        *option(opts.vSimEpsilon, "EPSILON"),  #386 (line in Coconut source)
        *option(opts.vSimEf, "EF"),  #387 (line in Coconut source)
        *option(opts.vSimFilter, "FILTER"),  #388 (line in Coconut source)
        *option(opts.vSimFilterEf, "FILTER-EF"),  #389 (line in Coconut source)
        *flag(opts.vSimTruth, "TRUTH"),  #390 (line in Coconut source)
        *flag(opts.vSimNoThread, "NOTHREAD")]  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_vSimOptsArgs)  #383 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def vsimOpts(key: ByteString, query: VSimQuery, opts: VSimOpts) -> Returning[_coconut.typing.Sequence[bytes]]:  #395 (line in Coconut source)
    """
    vsimOpts :: RedisCtx m f => ByteString -> VSimQuery -> VSimOpts -> m (f [ByteString])
    -- return elements similar to a given vector or element
    """  #399 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #400 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_7]  #400 (line in Coconut source)
        , ["VSIM", key, *_vSimQueryArgs(query), *_vSimOptsArgs(opts)])  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsimOpts)  #395 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def vsimWithScores(key: ByteString, query: VSimQuery) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #405 (line in Coconut source)
    """
    vsimWithScores :: RedisCtx m f => ByteString -> VSimQuery -> m (f [(ByteString, Double)])
    -- return elements similar to a given vector or element together with their
    --  similarity scores
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(vsimWithScoresOpts)(key, query, defaultVSimOpts)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsimWithScores)  #405 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def vsimWithScoresOpts(  #414 (line in Coconut source)
    key: ByteString,  #415 (line in Coconut source)
    query: VSimQuery,  #416 (line in Coconut source)
    opts: VSimOpts  #417 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]]:  #418 (line in Coconut source)
    """
    vsimWithScoresOpts :: RedisCtx m f => ByteString -> VSimQuery -> VSimOpts -> m (f [(ByteString, Double)])
    -- return elements similar to a given vector or element together with their
    --  similarity scores
    """  #423 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, float])]  #424 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[bytes, float])]', _coconut_type_expr_8],  #424 (line in Coconut source)
        ["VSIM", key, *_vSimQueryArgs(query), "WITHSCORES", *_vSimOptsArgs(opts)])  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsimWithScoresOpts)  #414 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def vsimWithScoresWithAttribs(  #430 (line in Coconut source)
    key: ByteString,  #431 (line in Coconut source)
    query: VSimQuery  #432 (line in Coconut source)
    ) -> Returning[VSimWithAttribsResponse]:  #433 (line in Coconut source)
    """
    vsimWithScoresWithAttribs :: RedisCtx m f => ByteString -> VSimQuery -> m (f VSimWithAttribsResponse)
    -- return elements similar to a given vector or element together with their
    --  similarity scores and JSON attributes
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(vsimWithScoresWithAttribsOpts)(key, query, defaultVSimOpts)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsimWithScoresWithAttribs)  #430 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def vsimWithScoresWithAttribsOpts(  #442 (line in Coconut source)
    key: ByteString,  #443 (line in Coconut source)
    query: VSimQuery,  #444 (line in Coconut source)
    opts: VSimOpts  #445 (line in Coconut source)
    ) -> Returning[VSimWithAttribsResponse]:  #446 (line in Coconut source)
    """
    vsimWithScoresWithAttribsOpts :: RedisCtx m f => ByteString -> VSimQuery -> VSimOpts -> m (f
        VSimWithAttribsResponse)
    -- return elements similar to a given vector or element together with their
    --  similarity scores and JSON attributes
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #453 (line in Coconut source)
        VSimWithAttribsResponse, [  #454 (line in Coconut source)
            "VSIM",  #456 (line in Coconut source)
            key,  #457 (line in Coconut source)
            *_vSimQueryArgs(query),  #458 (line in Coconut source)
            "WITHSCORES",  #459 (line in Coconut source)
            "WITHATTRIBS",  #460 (line in Coconut source)
            *_vSimOptsArgs(opts)])  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsimWithScoresWithAttribsOpts)  #442 (line in Coconut source)


__all__ = [  #466 (line in Coconut source)
    "VAddQuantization",  #467 (line in Coconut source)
    "VAddNoQuant",  #468 (line in Coconut source)
    "VAddQ8",  #469 (line in Coconut source)
    "VAddBin",  #470 (line in Coconut source)
    "VAddOpts",  #471 (line in Coconut source)
    "defaultVAddOpts",  #472 (line in Coconut source)
    "VQuantization",  #473 (line in Coconut source)
    "VQuantizationFP32",  #474 (line in Coconut source)
    "VQuantizationBin",  #475 (line in Coconut source)
    "VQuantizationQ8",  #476 (line in Coconut source)
    "VEmbRawResponse",  #477 (line in Coconut source)
    "VInfoResponse",  #478 (line in Coconut source)
    "VLinksResponse",  #479 (line in Coconut source)
    "VLinksWithScoresResponse",  #480 (line in Coconut source)
    "VSimQuery",  #481 (line in Coconut source)
    "VSimByElement",  #482 (line in Coconut source)
    "VSimByFp32",  #483 (line in Coconut source)
    "VSimByValues",  #484 (line in Coconut source)
    "VSimOpts",  #485 (line in Coconut source)
    "defaultVSimOpts",  #486 (line in Coconut source)
    "VSimWithAttribsResult",  #487 (line in Coconut source)
    "VSimWithAttribsResponse",  #488 (line in Coconut source)
    "vadd",  #489 (line in Coconut source)
    "vaddOpts",  #490 (line in Coconut source)
    "vcard",  #491 (line in Coconut source)
    "vdim",  #492 (line in Coconut source)
    "vemb",  #493 (line in Coconut source)
    "vembRaw",  #494 (line in Coconut source)
    "vgetattr",  #495 (line in Coconut source)
    "vinfo",  #496 (line in Coconut source)
    "vismember",  #497 (line in Coconut source)
    "vlinks",  #498 (line in Coconut source)
    "vlinksWithScores",  #499 (line in Coconut source)
    "vrandmember",  #500 (line in Coconut source)
    "vrandmemberCount",  #501 (line in Coconut source)
    "vrange",  #502 (line in Coconut source)
    "vrangeCount",  #503 (line in Coconut source)
    "vrem",  #504 (line in Coconut source)
    "vsetattr",  #505 (line in Coconut source)
    "vsim",  #506 (line in Coconut source)
    "vsimOpts",  #507 (line in Coconut source)
    "vsimWithScores",  #508 (line in Coconut source)
    "vsimWithScoresOpts",  #509 (line in Coconut source)
    "vsimWithScoresWithAttribs",  #510 (line in Coconut source)
    "vsimWithScoresWithAttribsOpts"]  #511 (line in Coconut source)
