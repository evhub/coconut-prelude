#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x29573313

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Crypto/PubKey/Keys.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.PubKey.Keys: what Curve25519, Curve448, Ed25519, and Ed448 share: keys
that are bytes, and points on their curves.

How long arithmetic takes depends on the numbers, as Python's ints do, so
someone who can time many signatures exactly might learn something about a key.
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



from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)


class Opaque(bytes):  #12 (line in Coconut source)
    """Bytes that are shown in hexadecimal."""  #13 (line in Coconut source)

    @_coconut_tco  #15 (line in Coconut source)
    def __show__(self) -> str:  #15 (line in Coconut source)
        return _coconut_tail_call_of(self.hex)()  #15 (line in Coconut source)


    @_coconut_tco  #17 (line in Coconut source)
    def __repr__(self) -> str:  #17 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #17 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #17 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #17 (line in Coconut source)

def montgomeryLadder(p: int, a24: int, bits: int, k: int, u: int) -> int:  #20 (line in Coconut source)
    """The u of k times a point, which is given by its u (RFC 7748)."""  #21 (line in Coconut source)

    def step(state: (_coconut.typing.Tuple[int, int, int, int]), t: int) -> (_coconut.typing.Tuple[int, int, int, int]):  #23 (line in Coconut source)
        x2, z2, x3, z3 = state if k >> t & 1 == 0 else (*state[2:], *state[:2])  #24 (line in Coconut source)
        a, b, c, d = x2 + z2, x2 - z2, x3 + z3, x3 - z3  #25 (line in Coconut source)
        aa, bb, da, cb = a * a % p, b * b % p, d * a % p, c * b % p  #26 (line in Coconut source)
        e = aa - bb  #27 (line in Coconut source)
        double = (aa * bb % p, e * (aa + a24 * e) % p)  #28 (line in Coconut source)
        total = ((da + cb)**2 % p, u * (da - cb)**2 % p)  #29 (line in Coconut source)
        return (*double, *total) if k >> t & 1 == 0 else (*total, *double)  #30 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #23 (line in Coconut source)


    x, z, _, _ = reduce(step, range(bits - 1, -1, -1), (1, 0, u % p, 1))  #32 (line in Coconut source)
    return x * pow(z, p - 2, p) % p  #33 (line in Coconut source)


#: x / z and y / z
if not TYPE_CHECKING: _coconut_lazy_annotate_def(montgomeryLadder)  #20 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    EdwardsPoint = _coconut.TypeAliasType("EdwardsPoint", '(_coconut.typing.Tuple[int, int, int])')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    EdwardsPoint = _coconut_type_alias('EdwardsPoint', '(_coconut.typing.Tuple[int, int, int])', _coconut.globals())  #37 (line in Coconut source)



class EdwardsCurve(_coconut.NamedTuple("EdwardsCurve", [("p", 'int'), ("a", 'int'), ("d", 'int'), ("order", 'int'), ("size", 'int'), ("base", 'EdwardsPoint')])):  #40 (line in Coconut source)
    """
    ax² + y² = 1 + dx²y², in the numbers modulo p, with how many multiples of
    the base there are, and how many bytes a point has.
    """  #51 (line in Coconut source)

    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('p', 'a', 'd', 'order', 'size', 'base')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        p: int  #40 (line in Coconut source)
        a: int  #40 (line in Coconut source)
        d: int  #40 (line in Coconut source)
        order: int  #40 (line in Coconut source)
        size: int  #40 (line in Coconut source)
        base: EdwardsPoint  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, a, d, order, size, base,) = _coconut.data_field_getters(6)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

    def plus(self, one: EdwardsPoint, other: EdwardsPoint) -> EdwardsPoint:  #53 (line in Coconut source)
        p = self.p  #54 (line in Coconut source)
        (x1, y1, z1), (x2, y2, z2) = one, other  #55 (line in Coconut source)
        a, c, d = z1 * z2 % p, x1 * x2 % p, y1 * y2 % p  #56 (line in Coconut source)
        b, e = a * a % p, self.d * c * d % p  #57 (line in Coconut source)
        f, g = b - e, b + e  #58 (line in Coconut source)
        return (  #59 (line in Coconut source)
            a * f * ((x1 + y1) * (x2 + y2) - c - d) % p,  #60 (line in Coconut source)
            a * g * (d - self.a * c) % p,  #61 (line in Coconut source)
            f * g % p)  #62 (line in Coconut source)


    def double(self, point: EdwardsPoint) -> EdwardsPoint:  #65 (line in Coconut source)
        p = self.p  #66 (line in Coconut source)
        x, y, z = point  #67 (line in Coconut source)
        c, d = x * x % p, y * y % p  #68 (line in Coconut source)
        e = self.a * c  #69 (line in Coconut source)
        f = e + d  #70 (line in Coconut source)
        j = f - 2 * z * z  #71 (line in Coconut source)
        return (((x + y)**2 - c - d) * j % p, f * (e - d) % p, f * j % p)  #72 (line in Coconut source)


    def times(self, n: int, point: EdwardsPoint) -> EdwardsPoint:  #74 (line in Coconut source)
        return reduce(  #75 (line in Coconut source)
            lambda acc, bit: (  #76 (line in Coconut source)
                self.double(acc)  #77 (line in Coconut source)
                if bit == "0"  #78 (line in Coconut source)
                else self.plus(self.double(acc), point)),  #79 (line in Coconut source)
            f"{n:b}",  #81 (line in Coconut source)
            (0, 1, 1))  #82 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def minus(self, one: EdwardsPoint, other: EdwardsPoint) -> EdwardsPoint:  #85 (line in Coconut source)
        _coconut_where_x_0, _coconut_where_y_0, _coconut_where_z_0 = other  #87 (line in Coconut source)

        return _coconut_tail_call_of(self.plus)(one, (-_coconut_where_x_0 % self.p, _coconut_where_y_0, _coconut_where_z_0))  #86 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def encode(self, point: EdwardsPoint) -> bytes:  #89 (line in Coconut source)
        """Its y, with the last bit of x."""  #90 (line in Coconut source)
        inverse = pow(point[2], -1, self.p)  #91 (line in Coconut source)
        x, y = point[0] * inverse % self.p, point[1] * inverse % self.p  #92 (line in Coconut source)
        return _coconut_tail_call_of((y | (x & 1) << (8 * self.size - 1)).to_bytes)(self.size, "little")  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def decode(self, b: bytes) -> Maybe[EdwardsPoint]:  #95 (line in Coconut source)
        p = self.p  #96 (line in Coconut source)
        n = int.from_bytes(b, "little")  #97 (line in Coconut source)
        sign, y = n >> (8 * self.size - 1), n & (1 << 8 * self.size - 1) - 1  #98 (line in Coconut source)
        if y >= p:  #99 (line in Coconut source)
            return nothing  #100 (line in Coconut source)
        square = (y * y - 1) * pow(self.d * y * y - self.a, -1, p) % p  #101 (line in Coconut source)
        # (one of these is a root if p % 8 is 5, and the first if p % 4 is 3)
        root = pow(square, (p + 3) // 8 if p % 8 == 5 else (p + 1) // 4, p)  #103 (line in Coconut source)
        other = root * pow(2, (p - 1) // 4, p) % p  #104 (line in Coconut source)
        x = root if root * root % p == square else other  #105 (line in Coconut source)
        if x * x % p != square or (x == 0 and sign == 1):  #106 (line in Coconut source)
            return nothing  #107 (line in Coconut source)
        return _coconut_tail_call_of(Just)((x if x & 1 == sign else p - x, y, 1))  #108 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'a', 'd', 'order', 'size', 'base'))  #108 (line in Coconut source)

__all__ = [  #111 (line in Coconut source)
    "Opaque",  #112 (line in Coconut source)
    "montgomeryLadder",  #113 (line in Coconut source)
    "EdwardsPoint",  #114 (line in Coconut source)
    "EdwardsCurve"]  #115 (line in Coconut source)
