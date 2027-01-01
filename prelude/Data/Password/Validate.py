#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4ee6bb2c

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Data/Password/Validate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Password.Validate (the password package): whether a password is good
enough to be a new one.

    policy = defaultPasswordPolicy._replace(uppercaseChars=1, digitChars=1)
    match validatePasswordPolicy(policy):
        case Right(valid):
            validatePassword(valid, mkPassword("pass"))
            # InvalidPassword([PasswordTooShort(8, 4), NotEnoughReqChars(Uppercase(), 1, 0), NotEnoughReqChars(Digit(), 1, 0)])
        case Left(reasons): ...

There's nothing like validatePasswordPolicyTH, which finds a mistake in a
policy when the program is compiled: a policy at the top of a module is checked
when it's imported.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.deriving import Ord  #19 (line in Coconut source)
from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.show import show  #21 (line in Coconut source)
from prelude.Data.Password.Types import Password  #22 (line in Coconut source)
from prelude.Data.Password.Types import unsafeShowPassword  #22 (line in Coconut source)


class CharSetPredicate(_coconut.NamedTuple("CharSetPredicate", [("getCharSetPredicate", '_coconut.typing.Callable[[str], bool]')])):  #25 (line in Coconut source)
    """
    newtype CharSetPredicate = CharSetPredicate {getCharSetPredicate :: Char -> Bool}
    -- which characters a password can have
    """  #29 (line in Coconut source)


    #: defaultCharSet :: String
    #: -- every character of ASCII that can be printed
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('getCharSetPredicate',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        getCharSetPredicate: _coconut.typing.Callable[[str], bool]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getCharSetPredicate,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getCharSetPredicate',))  #25 (line in Coconut source)

defaultCharSet: str = "".join(_coconut.map(chr, range(32, 127)))  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)


#: defaultCharSetPredicate :: CharSetPredicate
defaultCharSetPredicate: CharSetPredicate = CharSetPredicate(lambda c: " " <= c <= "~")  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


def isSpecial(c: str) -> bool:  #41 (line in Coconut source)
    """
    isSpecial :: Char -> Bool
    -- printable ASCII that isn't a letter or a digit
    """  #45 (line in Coconut source)
    return " " <= c <= "~" and not c.isalnum()  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSpecial)  #41 (line in Coconut source)


@deriving(Ord)  #49 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('CharacterCategory'))  #50 (line in Coconut source)
class _coconut_union_CharacterCategory(_coconut.union_base):  #50 (line in Coconut source)
    """
    data CharacterCategory = Uppercase | Lowercase | Special | Digit
    """  #53 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Uppercase], _coconut.typing.Type[Lowercase], _coconut.typing.Type[Special], _coconut.typing.Type[Digit]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CharacterCategory]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('Uppercase', 'Lowercase', 'Special', 'Digit')  #50 (line in Coconut source)
class Uppercase(_coconut_union_CharacterCategory, _coconut.collections.namedtuple("Uppercase", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class Lowercase(_coconut_union_CharacterCategory, _coconut.collections.namedtuple("Lowercase", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class Special(_coconut_union_CharacterCategory, _coconut.collections.namedtuple("Special", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class Digit(_coconut_union_CharacterCategory, _coconut.collections.namedtuple("Digit", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)



if TYPE_CHECKING:  #50 (line in Coconut source)
    CharacterCategory: _coconut.typing.TypeAlias = Uppercase | Lowercase | Special | Digit  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_CharacterCategory.__union_variants__ = (Uppercase, Lowercase, Special, Digit)  #50 (line in Coconut source)
    _coconut_union_CharacterCategory.__union__ = _coconut_union_CharacterCategory  #50 (line in Coconut source)
    CharacterCategory = _coconut_union_CharacterCategory  #50 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    def categoryToPredicate(category: CharacterCategory) -> _coconut.typing.Callable[[str], bool]:  #60 (line in Coconut source)
        """
    categoryToPredicate :: CharacterCategory -> Char -> Bool
    """  #60 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #60 (line in Coconut source)
            if _coconut.isinstance(category, Uppercase) or _coconut.isinstance(category, Lowercase) or _coconut.isinstance(category, Special) or _coconut.isinstance(category, Digit):  #60 (line in Coconut source)
                pass  #60 (line in Coconut source)
            else:  #60 (line in Coconut source)
                _coconut.match_must_be_total(category)  #60 (line in Coconut source)
        if _coconut.isinstance(category, Uppercase):  #65 (line in Coconut source)
            return lambda c: "A" <= c <= "Z"  #65 (line in Coconut source)
        if _coconut.isinstance(category, Lowercase):  #66 (line in Coconut source)
            return lambda c: "a" <= c <= "z"  #66 (line in Coconut source)
        if _coconut.isinstance(category, Special):  #67 (line in Coconut source)
            return isSpecial  #67 (line in Coconut source)
        if _coconut.isinstance(category, Digit):  #68 (line in Coconut source)
            return lambda c: "0" <= c <= "9"  #68 (line in Coconut source)


        raise _coconut.NotImplementedError  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_match_params('1 category', {"category": 'CharacterCategory', "return": '_coconut.typing.Callable[[str], bool]'})  #60 (line in Coconut source)
    def categoryToPredicate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """
    categoryToPredicate :: CharacterCategory -> Char -> Bool
    """  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Uppercase):  #65 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Uppercase, 'Uppercase', 0)  #65 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)

                return lambda c: "A" <= c <= "Z"  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Lowercase):  #66 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Lowercase, 'Lowercase', 0)  #66 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)

                return lambda c: "a" <= c <= "z"  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Special):  #67 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Special, 'Special', 0)  #67 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)

                return isSpecial  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Digit):  #68 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Digit, 'Digit', 0)  #68 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)

                return lambda c: "0" <= c <= "9"  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def categoryToPredicate', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




if TYPE_CHECKING:  #71 (line in Coconut source)
    class _coconut_data_fields_PasswordPolicy(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("PasswordPolicy", [("minimumLength", 'int'), ("maximumLength", 'int'), ("uppercaseChars", 'int'), ("lowercaseChars", 'int'), ("specialChars", 'int'), ("digitChars", 'int'), ("charSetPredicate", 'CharSetPredicate')])):  #71 (line in Coconut source)
        pass  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    _coconut_data_fields_PasswordPolicy = _coconut.NamedTuple("PasswordPolicy", [("minimumLength", 'int'), ("maximumLength", 'int'), ("uppercaseChars", 'int'), ("lowercaseChars", 'int'), ("specialChars", 'int'), ("digitChars", 'int'), ("charSetPredicate", 'CharSetPredicate')])  #71 (line in Coconut source)
class PasswordPolicy(_coconut_data_fields_PasswordPolicy):  #71 (line in Coconut source)
    """
    data PasswordPolicy = PasswordPolicy {
        minimumLength :: Int, maximumLength :: Int, uppercaseChars :: Int, lowercaseChars :: Int,
        specialChars :: Int, digitChars :: Int, charSetPredicate :: CharSetPredicate
    }
    -- how many of each kind there have to be, at least. Which characters there
    --  can be isn't part of comparing them
    """  #87 (line in Coconut source)

    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('minimumLength', 'maximumLength', 'uppercaseChars', 'lowercaseChars', 'specialChars', 'digitChars', 'charSetPredicate')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        minimumLength: int  #71 (line in Coconut source)
        maximumLength: int  #71 (line in Coconut source)
        uppercaseChars: int  #71 (line in Coconut source)
        lowercaseChars: int  #71 (line in Coconut source)
        specialChars: int  #71 (line in Coconut source)
        digitChars: int  #71 (line in Coconut source)
        charSetPredicate: CharSetPredicate  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minimumLength, maximumLength, uppercaseChars, lowercaseChars, specialChars, digitChars, charSetPredicate,) = _coconut.data_field_getters(7)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    def __new__(cls,  #71 (line in Coconut source)
        minimumLength: int,  #72 (line in Coconut source)
        maximumLength: int,  #73 (line in Coconut source)
        uppercaseChars: int,  #74 (line in Coconut source)
        lowercaseChars: int,  #75 (line in Coconut source)
        specialChars: int,  #76 (line in Coconut source)
        digitChars: int,  #77 (line in Coconut source)
        charSetPredicate: CharSetPredicate=defaultCharSetPredicate):  #78 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (minimumLength, maximumLength, uppercaseChars, lowercaseChars, specialChars, digitChars, charSetPredicate))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0]}  #71 (line in Coconut source)
        _field_defaults = {"charSetPredicate": __new__.__defaults__[0]}  #71 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #89 (line in Coconut source)
        return (_coconut.isinstance)(other, PasswordPolicy) and allButCSP(self) == allButCSP(  #90 (line in Coconut source)
            T.cast(PasswordPolicy, other))  #91 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #94 (line in Coconut source)
        return not self == other  #94 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #96 (line in Coconut source)
        return allButCSP(self) < allButCSP(other)  #96 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #98 (line in Coconut source)
        return allButCSP(self) <= allButCSP(other)  #98 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #100 (line in Coconut source)
        return allButCSP(self) > allButCSP(other)  #100 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #102 (line in Coconut source)
        return allButCSP(self) >= allButCSP(other)  #102 (line in Coconut source)


    def __hash__(self) -> int:  #104 (line in Coconut source)
        return hash(tuple(allButCSP(self)))  #104 (line in Coconut source)


    def __show__(self) -> str:  #106 (line in Coconut source)
        return ("PasswordPolicy {"  #107 (line in Coconut source)
            + ", ".join(  #108 (line in Coconut source)
                [f"{name} = {show(n)}"  #109 (line in Coconut source)
                for name, n in zip(PasswordPolicy._fields, allButCSP(self))])  #110 (line in Coconut source)
            + ", charSetPredicate = <FUNCTION>}")  #112 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minimumLength', 'maximumLength', 'uppercaseChars', 'lowercaseChars', 'specialChars', 'digitChars', 'charSetPredicate'))  #106 (line in Coconut source)

def allButCSP(policy: PasswordPolicy) -> T.List[int]:  #116 (line in Coconut source)
    """
    allButCSP :: PasswordPolicy -> [Int]
    """  #119 (line in Coconut source)
    return [  #120 (line in Coconut source)
        policy.minimumLength,  #121 (line in Coconut source)
        policy.maximumLength,  #122 (line in Coconut source)
        policy.uppercaseChars,  #123 (line in Coconut source)
        policy.lowercaseChars,  #124 (line in Coconut source)
        policy.specialChars,  #125 (line in Coconut source)
        policy.digitChars]  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allButCSP)  #116 (line in Coconut source)


@deriving(Ord)  #130 (line in Coconut source)
class ValidPasswordPolicy(_coconut.NamedTuple("ValidPasswordPolicy", [("fromValidPasswordPolicy", 'PasswordPolicy')])):  #131 (line in Coconut source)
    """
    newtype ValidPasswordPolicy = VPP {fromValidPasswordPolicy :: PasswordPolicy}
    -- made by validatePasswordPolicy
    """  #135 (line in Coconut source)


    #: defaultPasswordPolicy :: PasswordPolicy
    #: -- from 8 to 64 characters, whatever they are
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('fromValidPasswordPolicy',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        fromValidPasswordPolicy: PasswordPolicy  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromValidPasswordPolicy,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromValidPasswordPolicy',))  #131 (line in Coconut source)

defaultPasswordPolicy: PasswordPolicy = PasswordPolicy(8, 64, 0, 0, 0, 0)  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)

#: defaultPasswordPolicy_ :: ValidPasswordPolicy
defaultPasswordPolicy_: ValidPasswordPolicy = ValidPasswordPolicy(defaultPasswordPolicy)  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


#: type MinimumLength = Int
if TYPE_CHECKING:  #147 (line in Coconut source)
    MinimumLength = _coconut.TypeAliasType("MinimumLength", 'int')  # type: _coconut.typing.TypeAlias  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    MinimumLength = _coconut_type_alias('MinimumLength', 'int', _coconut.globals())  #147 (line in Coconut source)

#: type MaximumLength = Int
if TYPE_CHECKING:  #149 (line in Coconut source)
    MaximumLength = _coconut.TypeAliasType("MaximumLength", 'int')  # type: _coconut.typing.TypeAlias  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    MaximumLength = _coconut_type_alias('MaximumLength', 'int', _coconut.globals())  #149 (line in Coconut source)

#: type ProvidedLength = Int
if TYPE_CHECKING:  #151 (line in Coconut source)
    ProvidedLength = _coconut.TypeAliasType("ProvidedLength", 'int')  # type: _coconut.typing.TypeAlias  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    ProvidedLength = _coconut_type_alias('ProvidedLength', 'int', _coconut.globals())  #151 (line in Coconut source)

#: type MinimumAmount = Int
if TYPE_CHECKING:  #153 (line in Coconut source)
    MinimumAmount = _coconut.TypeAliasType("MinimumAmount", 'int')  # type: _coconut.typing.TypeAlias  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    MinimumAmount = _coconut_type_alias('MinimumAmount', 'int', _coconut.globals())  #153 (line in Coconut source)

#: type ProvidedAmount = Int
if TYPE_CHECKING:  #155 (line in Coconut source)
    ProvidedAmount = _coconut.TypeAliasType("ProvidedAmount", 'int')  # type: _coconut.typing.TypeAlias  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    ProvidedAmount = _coconut_type_alias('ProvidedAmount', 'int', _coconut.globals())  #155 (line in Coconut source)



@deriving(Ord)  #158 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('InvalidReason'))  #159 (line in Coconut source)
class _coconut_union_InvalidReason(_coconut.union_base):  #159 (line in Coconut source)
    """
    data InvalidReason
        = PasswordTooShort MinimumLength ProvidedLength
        | PasswordTooLong MaximumLength ProvidedLength
        | NotEnoughReqChars CharacterCategory MinimumAmount ProvidedAmount
        | InvalidCharacters Text
    """  #166 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PasswordTooShort], _coconut.typing.Type[PasswordTooLong], _coconut.typing.Type[NotEnoughReqChars], _coconut.typing.Type[InvalidCharacters]], ...]]'  #159 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_InvalidReason]]'  #159 (line in Coconut source)
    else:  #159 (line in Coconut source)
        _coconut_union_variants = ('PasswordTooShort', 'PasswordTooLong', 'NotEnoughReqChars', 'InvalidCharacters')  #159 (line in Coconut source)
class PasswordTooShort(_coconut_union_InvalidReason, _coconut.NamedTuple("PasswordTooShort", [("least", 'int'), ("provided", 'int')]), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('least', 'provided')  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        least: int  #167 (line in Coconut source)
        provided: int  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (least, provided,) = _coconut.data_field_getters(2)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('least', 'provided'))  #167 (line in Coconut source)
class PasswordTooLong(_coconut_union_InvalidReason, _coconut.NamedTuple("PasswordTooLong", [("most", 'int'), ("provided", 'int')]), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('most', 'provided')  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        most: int  #168 (line in Coconut source)
        provided: int  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (most, provided,) = _coconut.data_field_getters(2)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('most', 'provided'))  #168 (line in Coconut source)
class NotEnoughReqChars(_coconut_union_InvalidReason, _coconut.NamedTuple("NotEnoughReqChars", [("category", 'CharacterCategory'), ("least", 'int'), ("provided", 'int')]), _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('category', 'least', 'provided')  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        category: CharacterCategory  #169 (line in Coconut source)
        least: int  #169 (line in Coconut source)
        provided: int  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (category, least, provided,) = _coconut.data_field_getters(3)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('category', 'least', 'provided'))  #169 (line in Coconut source)
class InvalidCharacters(_coconut_union_InvalidReason, _coconut.NamedTuple("InvalidCharacters", [("characters", 'str')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('characters',)  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        characters: str  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (characters,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('characters',))  #170 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    InvalidReason: _coconut.typing.TypeAlias = PasswordTooShort | PasswordTooLong | NotEnoughReqChars | InvalidCharacters  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    _coconut_union_InvalidReason.__union_variants__ = (PasswordTooShort, PasswordTooLong, NotEnoughReqChars, InvalidCharacters)  #159 (line in Coconut source)
    _coconut_union_InvalidReason.__union__ = _coconut_union_InvalidReason  #159 (line in Coconut source)
    InvalidReason = _coconut_union_InvalidReason  #159 (line in Coconut source)

@deriving(Ord)  #173 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('InvalidPolicyReason'))  #174 (line in Coconut source)
class _coconut_union_InvalidPolicyReason(_coconut.union_base):  #174 (line in Coconut source)
    """
    data InvalidPolicyReason
        = InvalidLength MinimumLength MaximumLength            -- the least is more than the most
        | MaxLengthBelowZero MaximumLength
        | CategoryAmountsAboveMaxLength MaximumLength Int      -- it can't be long enough to have them all
        | InvalidCharSetPredicate CharacterCategory MinimumAmount   -- it can't have any of these
    """  #181 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    if TYPE_CHECKING:  #174 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[InvalidLength], _coconut.typing.Type[MaxLengthBelowZero], _coconut.typing.Type[CategoryAmountsAboveMaxLength], _coconut.typing.Type[InvalidCharSetPredicate]], ...]]'  #174 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_InvalidPolicyReason]]'  #174 (line in Coconut source)
    else:  #174 (line in Coconut source)
        _coconut_union_variants = ('InvalidLength', 'MaxLengthBelowZero', 'CategoryAmountsAboveMaxLength', 'InvalidCharSetPredicate')  #174 (line in Coconut source)
class InvalidLength(_coconut_union_InvalidPolicyReason, _coconut.NamedTuple("InvalidLength", [("least", 'int'), ("most", 'int')]), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('least', 'most')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        least: int  #182 (line in Coconut source)
        most: int  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (least, most,) = _coconut.data_field_getters(2)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('least', 'most'))  #182 (line in Coconut source)
class MaxLengthBelowZero(_coconut_union_InvalidPolicyReason, _coconut.NamedTuple("MaxLengthBelowZero", [("most", 'int')]), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('most',)  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        most: int  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (most,) = _coconut.data_field_getters(1)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('most',))  #183 (line in Coconut source)
class CategoryAmountsAboveMaxLength(_coconut_union_InvalidPolicyReason, _coconut.NamedTuple("CategoryAmountsAboveMaxLength", [("most", 'int'), ("total", 'int')]), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('most', 'total')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        most: int  #184 (line in Coconut source)
        total: int  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (most, total,) = _coconut.data_field_getters(2)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('most', 'total'))  #184 (line in Coconut source)
class InvalidCharSetPredicate(_coconut_union_InvalidPolicyReason, _coconut.NamedTuple("InvalidCharSetPredicate", [("category", 'CharacterCategory'), ("least", 'int')]), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('category', 'least')  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        category: CharacterCategory  #185 (line in Coconut source)
        least: int  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (category, least,) = _coconut.data_field_getters(2)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('category', 'least'))  #185 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    InvalidPolicyReason: _coconut.typing.TypeAlias = InvalidLength | MaxLengthBelowZero | CategoryAmountsAboveMaxLength | InvalidCharSetPredicate  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    _coconut_union_InvalidPolicyReason.__union_variants__ = (InvalidLength, MaxLengthBelowZero, CategoryAmountsAboveMaxLength, InvalidCharSetPredicate)  #174 (line in Coconut source)
    _coconut_union_InvalidPolicyReason.__union__ = _coconut_union_InvalidPolicyReason  #174 (line in Coconut source)
    InvalidPolicyReason = _coconut_union_InvalidPolicyReason  #174 (line in Coconut source)

class _coconut_union_ValidationResult(_coconut.union_base):  #188 (line in Coconut source)
    """
    data ValidationResult = ValidPassword | InvalidPassword [InvalidReason]
    """  #191 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    if TYPE_CHECKING:  #188 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ValidPassword], _coconut.typing.Type[InvalidPassword]], ...]]'  #188 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ValidationResult]]'  #188 (line in Coconut source)
    else:  #188 (line in Coconut source)
        _coconut_union_variants = ('ValidPassword', 'InvalidPassword')  #188 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ValidationResult = _coconut.class_named(_coconut_py_str('ValidationResult'))(_coconut_union_ValidationResult)  #188 (line in Coconut source)
class ValidPassword(_coconut_union_ValidationResult, _coconut.collections.namedtuple("ValidPassword", ()), _coconut.union_variant):  #192 (line in Coconut source)
    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ()  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)

class InvalidPassword(_coconut_union_ValidationResult, _coconut.NamedTuple("InvalidPassword", [("reasons", '_coconut.typing.Sequence[InvalidReason]')]), _coconut.union_variant):  #193 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('reasons',)  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        reasons: _coconut.typing.Sequence[InvalidReason]  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reasons,) = _coconut.data_field_getters(1)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reasons',))  #193 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    ValidationResult: _coconut.typing.TypeAlias = ValidPassword | InvalidPassword  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    _coconut_union_ValidationResult.__union_variants__ = (ValidPassword, InvalidPassword)  #188 (line in Coconut source)
    _coconut_union_ValidationResult.__union__ = _coconut_union_ValidationResult  #188 (line in Coconut source)
    ValidationResult = _coconut_union_ValidationResult  #188 (line in Coconut source)

def _required(policy: PasswordPolicy) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[CharacterCategory, int])]:  #196 (line in Coconut source)
    """How many there have to be of each category that there have to be any of."""  #197 (line in Coconut source)
    return [(category, n) for category, n in [  #198 (line in Coconut source)
        (Uppercase(), policy.uppercaseChars),  #199 (line in Coconut source)
        (Lowercase(), policy.lowercaseChars),  #200 (line in Coconut source)
        (Special(), policy.specialChars),  #201 (line in Coconut source)
        (Digit(), policy.digitChars)  #202 (line in Coconut source)
        ] if n > 0]  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #196 (line in Coconut source)


def validatePassword(valid: ValidPasswordPolicy, password: Password) -> ValidationResult:  #206 (line in Coconut source)
    """
    validatePassword :: ValidPasswordPolicy -> Password -> ValidationResult
    """  #209 (line in Coconut source)
    policy, text = valid.fromValidPasswordPolicy, unsafeShowPassword(password)  #210 (line in Coconut source)
    size, allowed = len(text), policy.charSetPredicate.getCharSetPredicate  #211 (line in Coconut source)
    invalid = "".join([c for c in text if not allowed(c)])  #212 (line in Coconut source)
    found = [  #213 (line in Coconut source)
        (category, least, len([*filter(categoryToPredicate(category), text),]))  #214 (line in Coconut source)
        for category, least in _required(policy)]  #215 (line in Coconut source)
    reasons: _coconut.typing.Sequence[InvalidReason] = [*(  #217 (line in Coconut source)
            [PasswordTooShort(policy.minimumLength, size),]  #219 (line in Coconut source)
            if size < policy.minimumLength  #220 (line in Coconut source)
            else []), *(  #221 (line in Coconut source)
            [PasswordTooLong(policy.maximumLength, size),]  #224 (line in Coconut source)
            if size > policy.maximumLength  #225 (line in Coconut source)
            else []),  #226 (line in Coconut source)
        *([InvalidCharacters(invalid),] if invalid else []), *(  #228 (line in Coconut source)
            NotEnoughReqChars(category, least, n)  #230 (line in Coconut source)
            for category, least, n in found  #231 (line in Coconut source)
            if n < least)]  #232 (line in Coconut source)
    return InvalidPassword(reasons) if reasons else ValidPassword()  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validatePassword)  #206 (line in Coconut source)


def isValidPassword(policy: ValidPasswordPolicy, password: Password) -> bool:  #238 (line in Coconut source)
    """
    isValidPassword :: ValidPasswordPolicy -> Password -> Bool
    """  #241 (line in Coconut source)
    return validatePassword(policy, password) == ValidPassword()  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidPassword)  #238 (line in Coconut source)


def validateCharSetPredicate(policy: PasswordPolicy) -> _coconut.typing.Sequence[InvalidPolicyReason]:  #245 (line in Coconut source)
    """
    validateCharSetPredicate :: PasswordPolicy -> [InvalidPolicyReason]
    """  #248 (line in Coconut source)
    return [  #249 (line in Coconut source)
        InvalidCharSetPredicate(category, least)  #250 (line in Coconut source)
        for category, least in _required(policy)  #251 (line in Coconut source)
        if not any(map(  #252 (line in Coconut source)
            policy.charSetPredicate.getCharSetPredicate,  #253 (line in Coconut source)
            filter(categoryToPredicate(category), defaultCharSet)))]  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateCharSetPredicate)  #245 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def validatePasswordPolicy(  #259 (line in Coconut source)
    policy: PasswordPolicy  #260 (line in Coconut source)
    ) -> Either[_coconut.typing.Sequence[InvalidPolicyReason], ValidPasswordPolicy]:  #261 (line in Coconut source)
    """
    validatePasswordPolicy :: PasswordPolicy -> Either [InvalidPolicyReason] ValidPasswordPolicy
    -- whether there's any password that it would allow
    """  #265 (line in Coconut source)
    least, most = policy.minimumLength, policy.maximumLength  #266 (line in Coconut source)
    total = sum((n for _, n in _required(policy)))  #267 (line in Coconut source)
    reasons: _coconut.typing.Sequence[InvalidPolicyReason] = [  #268 (line in Coconut source)
        *([MaxLengthBelowZero(most),] if most <= 0 else []),  #269 (line in Coconut source)
        *([InvalidLength(least, most),] if least > most else []),  #270 (line in Coconut source)
        *([CategoryAmountsAboveMaxLength(most, total),] if total > most > 0 else []),  #271 (line in Coconut source)
        *validateCharSetPredicate(policy)]  #272 (line in Coconut source)
    if reasons:  #274 (line in Coconut source)
        return _coconut_tail_call_of(Left)(reasons)  #274 (line in Coconut source)
    return _coconut_tail_call_of(Right)(ValidPasswordPolicy(policy))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validatePasswordPolicy)  #259 (line in Coconut source)


__all__ = [  #277 (line in Coconut source)
    "CharSetPredicate",  #278 (line in Coconut source)
    "defaultCharSet",  #279 (line in Coconut source)
    "defaultCharSetPredicate",  #280 (line in Coconut source)
    "isSpecial",  #281 (line in Coconut source)
    "CharacterCategory",  #282 (line in Coconut source)
    "Uppercase",  #283 (line in Coconut source)
    "Lowercase",  #284 (line in Coconut source)
    "Special",  #285 (line in Coconut source)
    "Digit",  #286 (line in Coconut source)
    "categoryToPredicate",  #287 (line in Coconut source)
    "PasswordPolicy",  #288 (line in Coconut source)
    "allButCSP",  #289 (line in Coconut source)
    "ValidPasswordPolicy",  #290 (line in Coconut source)
    "defaultPasswordPolicy",  #291 (line in Coconut source)
    "defaultPasswordPolicy_",  #292 (line in Coconut source)
    "MinimumLength",  #293 (line in Coconut source)
    "MaximumLength",  #294 (line in Coconut source)
    "ProvidedLength",  #295 (line in Coconut source)
    "MinimumAmount",  #296 (line in Coconut source)
    "ProvidedAmount",  #297 (line in Coconut source)
    "InvalidReason",  #298 (line in Coconut source)
    "PasswordTooShort",  #299 (line in Coconut source)
    "PasswordTooLong",  #300 (line in Coconut source)
    "NotEnoughReqChars",  #301 (line in Coconut source)
    "InvalidCharacters",  #302 (line in Coconut source)
    "InvalidPolicyReason",  #303 (line in Coconut source)
    "InvalidLength",  #304 (line in Coconut source)
    "MaxLengthBelowZero",  #305 (line in Coconut source)
    "CategoryAmountsAboveMaxLength",  #306 (line in Coconut source)
    "InvalidCharSetPredicate",  #307 (line in Coconut source)
    "ValidationResult",  #308 (line in Coconut source)
    "ValidPassword",  #309 (line in Coconut source)
    "InvalidPassword",  #310 (line in Coconut source)
    "validatePassword",  #311 (line in Coconut source)
    "isValidPassword",  #312 (line in Coconut source)
    "validateCharSetPredicate",  #313 (line in Coconut source)
    "validatePasswordPolicy"]  #314 (line in Coconut source)
