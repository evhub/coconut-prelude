#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2ea09631

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Crypto/Skein.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.Skein (the skein package): the Skein hash functions, and codes that only
someone who has a key can have made from a message, which are as quick to make.

    skeinHash(Skein_512_512(), message)
    skeinMAC(Skein_512_256(), key, message)

Haskell tells from the result's type which one to make, which is the first argument
here. The first number in its name is how many bits it works on at once, and the other
one how many there are in the result. `skeinInit`, `skeinUpdate`, and `skeinFinalize`
hash something in pieces; `skeinInit` with a key is worth keeping, since most of a
short message's code goes into the key.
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



import struct as _struct  #15 (line in Coconut source)

from prelude.Data.ByteArray import ByteArrayAccess  #17 (line in Coconut source)
from prelude.Data.ByteArray import convert  #17 (line in Coconut source)


class _coconut_union_SkeinAlgorithm(_coconut.union_base):  #20 (line in Coconut source)
    """
    -- the instances of Skein; for any other, there's Skein(state, output), in bits
    """  #23 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Skein_256_128], _coconut.typing.Type[Skein_256_160], _coconut.typing.Type[Skein_256_224], _coconut.typing.Type[Skein_256_256], _coconut.typing.Type[Skein_512_128], _coconut.typing.Type[Skein_512_160], _coconut.typing.Type[Skein_512_224], _coconut.typing.Type[Skein_512_256], _coconut.typing.Type[Skein_512_384], _coconut.typing.Type[Skein_512_512], _coconut.typing.Type[Skein_1024_384], _coconut.typing.Type[Skein_1024_512], _coconut.typing.Type[Skein_1024_1024], _coconut.typing.Type[Skein]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SkeinAlgorithm]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('Skein_256_128', 'Skein_256_160', 'Skein_256_224', 'Skein_256_256', 'Skein_512_128', 'Skein_512_160', 'Skein_512_224', 'Skein_512_256', 'Skein_512_384', 'Skein_512_512', 'Skein_1024_384', 'Skein_1024_512', 'Skein_1024_1024', 'Skein')  #20 (line in Coconut source)

    def __sizes__(self: SkeinAlgorithm) -> (_coconut.typing.Tuple[int, int]):  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
        """How many bytes its blocks and its results have."""  #40 (line in Coconut source)
        _coconut_case_match_to_0 = self  #41 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        if TYPE_CHECKING:  #42 (line in Coconut source)
            _coconut_match_set_name_state = _coconut.unmatched  #42 (line in Coconut source)
            _coconut_match_set_name_output = _coconut.unmatched  #42 (line in Coconut source)
            state = _coconut.unmatched  #42 (line in Coconut source)
            output = _coconut.unmatched  #42 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Skein):  #42 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Skein and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Skein, 'Skein', 2)  #42 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #42 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_0[0]  #42 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_temp_0[1]  #42 (line in Coconut source)
                _coconut_case_match_check_0 = True  #42 (line in Coconut source)
        if _coconut_case_match_check_0:  #42 (line in Coconut source)
            state = _coconut_match_set_name_state  #42 (line in Coconut source)
            output = _coconut_match_set_name_output  #42 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #42 (line in Coconut source)
            return state // 8, output // 8  #43 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                assert not _coconut.isinstance(self, Skein)  #44 (line in Coconut source)
            _, size, result = type(self).__name__.split("_")  #45 (line in Coconut source)
            return int(size) // 8, int(result) // 8  #46 (line in Coconut source)


    # Threefish, the cipher of blocks that Skein is made from:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #20 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SkeinAlgorithm = _coconut.class_named(_coconut_py_str('SkeinAlgorithm'))(_coconut_union_SkeinAlgorithm)  #20 (line in Coconut source)
class Skein_256_128(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_256_128", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class Skein_256_160(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_256_160", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class Skein_256_224(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_256_224", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class Skein_256_256(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_256_256", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

class Skein_512_128(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_512_128", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class Skein_512_160(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_512_160", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class Skein_512_224(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_512_224", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class Skein_512_256(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_512_256", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class Skein_512_384(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_512_384", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class Skein_512_512(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_512_512", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class Skein_1024_384(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_1024_384", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class Skein_1024_512(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_1024_512", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class Skein_1024_1024(_coconut_union_SkeinAlgorithm, _coconut.collections.namedtuple("Skein_1024_1024", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class Skein(_coconut_union_SkeinAlgorithm, _coconut.NamedTuple("Skein", [("state", 'int'), ("output", 'int')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('state', 'output')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        state: int  #37 (line in Coconut source)
        output: int  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, output,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'output'))  #37 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    SkeinAlgorithm: _coconut.typing.TypeAlias = Skein_256_128 | Skein_256_160 | Skein_256_224 | Skein_256_256 | Skein_512_128 | Skein_512_160 | Skein_512_224 | Skein_512_256 | Skein_512_384 | Skein_512_512 | Skein_1024_384 | Skein_1024_512 | Skein_1024_1024 | Skein  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_SkeinAlgorithm.__union_variants__ = (Skein_256_128, Skein_256_160, Skein_256_224, Skein_256_256, Skein_512_128, Skein_512_160, Skein_512_224, Skein_512_256, Skein_512_384, Skein_512_512, Skein_1024_384, Skein_1024_512, Skein_1024_1024, Skein)  #20 (line in Coconut source)
    _coconut_union_SkeinAlgorithm.__union__ = _coconut_union_SkeinAlgorithm  #20 (line in Coconut source)
    SkeinAlgorithm = _coconut_union_SkeinAlgorithm  #20 (line in Coconut source)

class _Threefish(_coconut.NamedTuple("_Threefish", [("rotations", '_coconut.typing.Sequence[_coconut.typing.Sequence[int]]'), ("order", '_coconut.typing.Sequence[int]'), ("rounds", 'int')])):  #52 (line in Coconut source)
    """
    How far each round turns its words (the rounds after the eighth start over), what
    order it leaves the words in, and how many rounds there are.
    """  #56 (line in Coconut source)


    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('rotations', 'order', 'rounds')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        rotations: _coconut.typing.Sequence[_coconut.typing.Sequence[int]]  #52 (line in Coconut source)
        order: _coconut.typing.Sequence[int]  #52 (line in Coconut source)
        rounds: int  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rotations, order, rounds,) = _coconut.data_field_getters(3)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rotations', 'order', 'rounds'))  #52 (line in Coconut source)

_THREEFISH = {  #59 (line in Coconut source)
    32: _Threefish(  #60 (line in Coconut source)
        [[14, 16], [52, 57], [23, 40], [5, 37], [25, 33], [46, 12], [58, 22], [32, 32]],  #61 (line in Coconut source)
        [0, 3, 2, 1],  #62 (line in Coconut source)
        72),  #63 (line in Coconut source)
    64: _Threefish([  #65 (line in Coconut source)
            [46, 36, 19, 37],  #67 (line in Coconut source)
            [33, 27, 14, 42],  #68 (line in Coconut source)
            [17, 49, 36, 39],  #69 (line in Coconut source)
            [44, 9, 54, 56],  #70 (line in Coconut source)
            [39, 30, 34, 24],  #71 (line in Coconut source)
            [13, 50, 10, 17],  #72 (line in Coconut source)
            [25, 29, 39, 43],  #73 (line in Coconut source)
            [8, 35, 56, 22]],  #74 (line in Coconut source)
        [2, 1, 4, 7, 6, 5, 0, 3],  #76 (line in Coconut source)
        72),  #77 (line in Coconut source)
    128: _Threefish([  #79 (line in Coconut source)
            [24, 13, 8, 47, 8, 17, 22, 37],  #81 (line in Coconut source)
            [38, 19, 10, 55, 49, 18, 23, 52],  #82 (line in Coconut source)
            [33, 4, 51, 13, 34, 41, 59, 17],  #83 (line in Coconut source)
            [5, 20, 48, 41, 47, 28, 16, 25],  #84 (line in Coconut source)
            [41, 9, 37, 31, 12, 47, 44, 30],  #85 (line in Coconut source)
            [16, 34, 56, 51, 4, 53, 42, 41],  #86 (line in Coconut source)
            [31, 44, 47, 46, 19, 42, 44, 25],  #87 (line in Coconut source)
            [9, 48, 35, 52, 23, 31, 37, 20]],  #88 (line in Coconut source)
        [0, 9, 2, 13, 6, 11, 4, 15, 10, 7, 12, 3, 14, 5, 8, 1],  #90 (line in Coconut source)
        80)}  #91 (line in Coconut source)

_WORD = 2**64 - 1  #95 (line in Coconut source)

#: What a key's last word is the xor of the others and this.
_PARITY = 0x1BD11BDAA9FC1A22  #98 (line in Coconut source)


def _threefish(key: _coconut.typing.Sequence[int], tweak: (_coconut.typing.Tuple[int, int]), words: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #101 (line in Coconut source)
    """Encrypts a block of 4, 8, or 16 words."""  #102 (line in Coconut source)
    n = len(key)  #103 (line in Coconut source)
    fish = _THREEFISH[n * 8]  #104 (line in Coconut source)
    keys = [*key, reduce((_coconut.operator.xor), key, _PARITY)] * 2  #105 (line in Coconut source)
    tweaks = [*tweak, tweak[0] ^ tweak[1]] * 2  #106 (line in Coconut source)

    def add_key(ws: _coconut.typing.Sequence[int], i: int) -> _coconut.typing.Sequence[int]:  #108 (line in Coconut source)
        start, t = i % (n + 1), i % 3  #109 (line in Coconut source)
        added = [0,] * (n - 3) + [tweaks[t], tweaks[t + 1], i]  #110 (line in Coconut source)
        return [  #111 (line in Coconut source)
            (w + k + a) & _WORD for w, k, a in zip(ws, keys[start:], added)]  #112 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add_key, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #108 (line in Coconut source)


    def turn(ws: _coconut.typing.Sequence[int], rotations: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #115 (line in Coconut source)
        sums = [(a + b) & _WORD for a, b in zip(ws[::2], ws[1::2])]  #116 (line in Coconut source)
        turned = [  #117 (line in Coconut source)
            (b << r & _WORD | b >> 64 - r) ^ a  #118 (line in Coconut source)
            for a, b, r in zip(sums, ws[1::2], rotations)]  #119 (line in Coconut source)
        mixed = list(flatten(zip(sums, turned)))  #121 (line in Coconut source)
        return [mixed[i] for i in fish.order]  #122 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(turn, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #115 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def four_rounds(ws: _coconut.typing.Sequence[int], i: int) -> _coconut.typing.Sequence[int]:  #124 (line in Coconut source)
        _coconut_where_rotations_0 = fish.rotations[:4] if i % 2 == 0 else fish.rotations[4:]  #126 (line in Coconut source)

        return _coconut_tail_call_of(add_key)(reduce(turn, _coconut_where_rotations_0, ws), i + 1)  #125 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(four_rounds, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #124 (line in Coconut source)


    return reduce(four_rounds, range(fish.rounds // 4), add_key(words, 0))  #128 (line in Coconut source)


# Skein itself, which makes a chain of blocks, each with its own kind and position:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_threefish)  #101 (line in Coconut source)


_KEY, _CONFIG, _MESSAGE, _OUTPUT = 0, 4, 48, 63  #133 (line in Coconut source)

_FIRST, _FINAL = 1 << 62, 1 << 63  #135 (line in Coconut source)


def _blocks(  #138 (line in Coconut source)
    kind: int,  #139 (line in Coconut source)
    chain: _coconut.typing.Sequence[int],  #140 (line in Coconut source)
    position: int,  #141 (line in Coconut source)
    b: bytes,  #142 (line in Coconut source)
    final: bool=False) -> _coconut.typing.Sequence[int]:  #143 (line in Coconut source)
    """Goes on with the chain. Only the last block of all can be shorter than others."""  #145 (line in Coconut source)
    size = len(chain) * 8  #146 (line in Coconut source)
    layout = f"<{len(chain)}Q"  #147 (line in Coconut source)

    def step(key: _coconut.typing.Sequence[int], start: int) -> _coconut.typing.Sequence[int]:  #149 (line in Coconut source)
        block = b[start:start + size]  #150 (line in Coconut source)
        end = position + start + len(block)  #151 (line in Coconut source)
        flags = (_FIRST if position + start == 0 else 0) | (  #152 (line in Coconut source)
            _FINAL if final and start + size >= len(b) else 0)  #153 (line in Coconut source)
        words = _struct.unpack(layout, block.ljust(size, b"\0"))  #155 (line in Coconut source)
        return list(  #156 (line in Coconut source)
            map((_coconut.operator.xor), _threefish(key, (end, kind << 56 | flags), words), words))  #157 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #149 (line in Coconut source)


    return reduce(step, range(0, max(len(b), 1), size), chain)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks)  #138 (line in Coconut source)


class SkeinCtx(_coconut.NamedTuple("SkeinCtx", [("output", 'int'), ("chain", '_coconut.typing.Sequence[int]'), ("position", 'int'), ("left", 'bytes')])):  #163 (line in Coconut source)
    """
    -- the context of a hash, which doesn't change: adding more makes a new one
    """  #166 (line in Coconut source)

    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('output', 'chain', 'position', 'left')  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        output: int  #163 (line in Coconut source)
        chain: _coconut.typing.Sequence[int]  #163 (line in Coconut source)
        position: int  #163 (line in Coconut source)
        left: bytes  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (output, chain, position, left,) = _coconut.data_field_getters(4)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)

    def __repr__(self) -> str:  #168 (line in Coconut source)
        return "<SkeinCtx>"  #168 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('output', 'chain', 'position', 'left'))  #168 (line in Coconut source)

def skeinInit(alg: SkeinAlgorithm, key: ByteArrayAccess=b"") -> SkeinCtx:  #171 (line in Coconut source)
    """
    initialCtx :: Hash ctx d => ctx, or skeinMACKey :: Skein d => B.ByteString -> ctx
    """  #174 (line in Coconut source)
    _coconut_where_size_0, _coconut_where_output_0 = alg.__sizes__()  #176 (line in Coconut source)
    _coconut_where_zeros_0 = [0,] * (_coconut_where_size_0 // 8)  #177 (line in Coconut source)
    _coconut_where_secret_0 = convert(key)  #178 (line in Coconut source)
    _coconut_where_keyed_0 = _blocks(_KEY, _coconut_where_zeros_0, 0, _coconut_where_secret_0, final=True) if _coconut_where_secret_0 else _coconut_where_zeros_0  #179 (line in Coconut source)
    _coconut_where_config_0 = _struct.pack("<4sHHQ16x", b"SHA3", 1, 0, _coconut_where_output_0 * 8)  #180 (line in Coconut source)


    return SkeinCtx(_coconut_where_output_0, _blocks(_CONFIG, _coconut_where_keyed_0, 0, _coconut_where_config_0, final=True), 0, b"")  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skeinInit)  #171 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def skeinUpdate(ctx: SkeinCtx, b: ByteArrayAccess) -> SkeinCtx:  #183 (line in Coconut source)
    """
    updateCtx :: Hash ctx d => ctx -> B.ByteString -> ctx
    """  #186 (line in Coconut source)
    size = len(ctx.chain) * 8  #187 (line in Coconut source)
    whole = ctx.left + convert(b)  #188 (line in Coconut source)
    # The last block has to wait, since it's marked as the last one.
    ready = max(len(whole) - 1, 0) // size * size  #190 (line in Coconut source)
    if ready:  #197 (line in Coconut source)
        return _coconut_tail_call_of(ctx._replace)(  #192 (line in Coconut source)
                chain=_blocks(_MESSAGE, ctx.chain, ctx.position, whole[:ready]),  #193 (line in Coconut source)
                position=ctx.position + ready,  #194 (line in Coconut source)
                left=whole[ready:])  #195 (line in Coconut source)
    return _coconut_tail_call_of(ctx._replace)(left=whole)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skeinUpdate)  #183 (line in Coconut source)


def skeinFinalize(ctx: SkeinCtx) -> bytes:  #202 (line in Coconut source)
    """
    finalize :: Hash ctx d => ctx -> B.ByteString -> d
    """  #205 (line in Coconut source)
    size = len(ctx.chain) * 8  #206 (line in Coconut source)
    layout = f"<{len(ctx.chain)}Q"  #207 (line in Coconut source)
    chain = _blocks(_MESSAGE, ctx.chain, ctx.position, ctx.left, final=True)  #208 (line in Coconut source)
    results = [  #209 (line in Coconut source)
        _blocks(_OUTPUT, chain, 0, _struct.pack("<Q", i), final=True)  #210 (line in Coconut source)
        for i in range(-(-ctx.output // size))]  #211 (line in Coconut source)
    return b"".join((_struct.pack(layout, *words) for words in results))[:ctx.output]  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skeinFinalize)  #202 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def skeinHash(alg: SkeinAlgorithm, b: ByteArrayAccess) -> bytes:  #216 (line in Coconut source)
    """
    hash' :: Hash ctx d => B.ByteString -> d
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(skeinFinalize)(skeinUpdate(skeinInit(alg), b))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skeinHash)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def skeinMAC(alg: SkeinAlgorithm, key: ByteArrayAccess, b: ByteArrayAccess) -> bytes:  #223 (line in Coconut source)
    """
    skeinMAC' :: (Skein skeinCtx digest, Hash skeinCtx digest) => B.ByteString -> B.ByteString -> digest
    -- compare one with Data.ByteArray's constEq
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(skeinFinalize)(skeinUpdate(skeinInit(alg, key), b))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skeinMAC)  #223 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "Skein",  #232 (line in Coconut source)
    "SkeinAlgorithm",  #233 (line in Coconut source)
    "SkeinCtx",  #234 (line in Coconut source)
    "Skein_1024_1024",  #235 (line in Coconut source)
    "Skein_1024_384",  #236 (line in Coconut source)
    "Skein_1024_512",  #237 (line in Coconut source)
    "Skein_256_128",  #238 (line in Coconut source)
    "Skein_256_160",  #239 (line in Coconut source)
    "Skein_256_224",  #240 (line in Coconut source)
    "Skein_256_256",  #241 (line in Coconut source)
    "Skein_512_128",  #242 (line in Coconut source)
    "Skein_512_160",  #243 (line in Coconut source)
    "Skein_512_224",  #244 (line in Coconut source)
    "Skein_512_256",  #245 (line in Coconut source)
    "Skein_512_384",  #246 (line in Coconut source)
    "Skein_512_512",  #247 (line in Coconut source)
    "skeinFinalize",  #248 (line in Coconut source)
    "skeinHash",  #249 (line in Coconut source)
    "skeinInit",  #250 (line in Coconut source)
    "skeinMAC",  #251 (line in Coconut source)
    "skeinUpdate"]  #252 (line in Coconut source)
